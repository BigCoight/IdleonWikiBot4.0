"""Split a module into a package by a plan: {submodule: {"doc": str, "names": [...]}}.

Usage: split.py <module.py> <plan.json> [--package-doc-from-module] [--dry]

- Every top-level definition goes to the submodule naming it; unnamed ones go to the
  plan's "rest" key (required when anything is left).
- A definition's segment runs from the end of the previous top-level statement, so its
  leading comments and `#:` doc lines travel with it.
- Each submodule gets `from __future__ import annotations`, the original imports filtered
  to the names it uses (TYPE_CHECKING blocks kept as blocks), and sibling imports.
- `__init__.py` keeps the module docstring, and re-exports nothing.
- Importers in idleonwikibot/, tests/ and docs/ are rewritten: `from pkg.mod import A, B`
  becomes one line per submodule. `pkg.mod.X` strings (patch targets) are rewritten to the
  submodule defining X; uses through `import pkg.mod` / `mod.X` are reported.
"""
from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd()


def segments(src: str, tree: ast.Module):
    lines = src.splitlines(keepends=True)
    body = tree.body
    start_index = 0
    # skip docstring
    doc = None
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) and isinstance(body[0].value.value, str):
        doc = "".join(lines[: body[0].end_lineno])
        start_index = 1
    prev_end = body[0].end_lineno if doc else 0
    out = []
    for node in body[start_index:]:
        first = node.lineno
        if hasattr(node, "decorator_list") and node.decorator_list:
            first = min(d.lineno for d in node.decorator_list)
        # leading comments: walk back from first-1 over comment/blank lines but not past prev_end
        seg_start = first - 1
        k = first - 2
        while k >= prev_end and (lines[k].strip().startswith("#") or not lines[k].strip()):
            k -= 1
        seg_start = k + 1
        # drop leading blank lines
        while seg_start < first - 1 and not lines[seg_start].strip():
            seg_start += 1
        text = "".join(lines[seg_start: node.end_lineno])
        out.append((node, text))
        prev_end = node.end_lineno
    return doc, out


def bound_names(node: ast.stmt) -> list[str]:
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return [node.name]
    if isinstance(node, ast.Assign):
        out = []
        for t in node.targets:
            out += [n.id for n in ast.walk(t) if isinstance(n, ast.Name)]
        return out
    if isinstance(node, (ast.AnnAssign, ast.AugAssign)) and isinstance(node.target, ast.Name):
        return [node.target.id]
    if isinstance(node, ast.TypeAlias):
        return [node.name.id]
    return []


def is_import(node: ast.stmt) -> bool:
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        return True
    if isinstance(node, ast.If) and "TYPE_CHECKING" in ast.unparse(node.test):
        return all(isinstance(x, (ast.Import, ast.ImportFrom)) for x in node.body)
    return False


def used(node: ast.AST) -> set[str]:
    found = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
    found.add("TYPE_CHECKING")
    annotations = []
    for n in ast.walk(node):
        if isinstance(n, ast.arg) and n.annotation is not None:
            annotations.append(n.annotation)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.returns is not None:
            annotations.append(n.returns)
        elif isinstance(n, ast.AnnAssign):
            annotations.append(n.annotation)
    for a in annotations:
        for c in ast.walk(a):
            if isinstance(c, ast.Constant) and isinstance(c.value, str):
                found |= set(re.findall(r"[A-Za-z_]\w*", c.value))
    return found


def import_lines(node: ast.stmt, need: set[str], indent: str = "") -> list[str]:
    out = []
    if isinstance(node, ast.ImportFrom):
        keep = [a for a in node.names if (a.asname or a.name) in need]
        if keep:
            mod = "." * node.level + (node.module or "")
            out.append(indent + f"from {mod} import " + ", ".join(a.name + (f" as {a.asname}" if a.asname else "") for a in keep))
    elif isinstance(node, ast.Import):
        keep = [a for a in node.names if (a.asname or a.name.split(".")[0]) in need]
        for a in keep:
            out.append(indent + f"import {a.name}" + (f" as {a.asname}" if a.asname else ""))
    elif isinstance(node, ast.If):
        inner = []
        for x in node.body:
            inner += import_lines(x, need, indent + "    ")
        if inner:
            out.append(f"if {ast.unparse(node.test)}:")
            out += inner
    return out


def rewrite_only(package: Path) -> None:
    """Rewrite importers of an existing package's old module path."""
    pkg_mod = ".".join(package.parts)
    where, rename = {}, {}
    for f in package.glob("*.py"):
        if f.stem == "__init__":
            continue
        rename[f.stem] = f.stem
        for node in ast.parse(f.read_text(encoding="utf-8")).body:
            for n in bound_names(node):
                where[n] = f"{pkg_mod}.{f.stem}"
    rewrite_importers(pkg_mod, where, rename, package)


def main() -> None:
    if sys.argv[1] == "--rewrite-only":
        rewrite_only(Path(sys.argv[2]))
        return
    path = Path(sys.argv[1])
    plan = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    siblings = bool(plan.pop("__siblings__", False))
    dry = "--dry" in sys.argv
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    doc, segs = segments(src, tree)
    pkg_mod = ".".join(path.with_suffix("").parts)
    owner: dict[str, str] = {}
    for sub, spec in plan.items():
        for n in spec.get("names", []):
            owner[n] = sub
    imports = [node for node, _ in segs if is_import(node)]
    future = [node for node in imports if isinstance(node, ast.ImportFrom) and node.module == "__future__"]
    imports = [n for n in imports if n not in future]
    parts: dict[str, list[tuple[ast.stmt, str]]] = {sub: [] for sub in plan}
    defined_in: dict[str, str] = {}
    leftovers = []
    for node, text in segs:
        if is_import(node) or node in future:
            continue
        names = bound_names(node)
        sub = next((owner[n] for n in names if n in owner), None)
        if sub is None:
            if "rest" not in plan:
                leftovers.append((names, text[:80]))
                continue
            sub = "rest"
        parts[sub].append((node, text))
        for n in names:
            defined_in[n] = sub
    if leftovers:
        print("UNASSIGNED:", leftovers)
        sys.exit(1)
    for n in owner:
        if n not in defined_in:
            print("PLAN NAMES MISSING FROM MODULE:", n)
            sys.exit(1)
    rename = {sub: plan[sub].get("file", sub) for sub in plan}
    base_mod = ".".join(path.parent.parts) if siblings else pkg_mod
    files: dict[str, str] = {}
    for sub, items in parts.items():
        if not items:
            continue
        need = set()
        for node, _ in items:
            need |= used(node)
        own = {n for node, _ in items for n in bound_names(node)}
        head = doc.rstrip(chr(10)) if plan[sub]["doc"] == "@module" and doc else f'"""{plan[sub]["doc"]}"""'
        lines = [head, "", "from __future__ import annotations", ""]
        for node in imports:
            lines += import_lines(node, need)
        sib: dict[str, list[str]] = {}
        for n in sorted(need - own):
            if n in defined_in and defined_in[n] != sub:
                sib.setdefault(defined_in[n], []).append(n)
        for other, names in sorted(sib.items()):
            lines.append(f"from {base_mod}.{rename[other]} import " + ", ".join(sorted(names)))
        body = "\n\n\n".join(text.rstrip("\n") for _, text in items)
        files[rename[sub]] = "\n".join(lines) + "\n\n\n" + body + "\n"
    target = path.with_suffix("")
    init = (doc or f'"""{pkg_mod}."""\n')
    if dry:
        for f, t in files.items():
            print(f, len(t.splitlines()))
        return
    if siblings:
        path.unlink()
        for f, t in files.items():
            (path.parent / f"{f}.py").write_text(t, encoding="utf-8")
        target = path.parent / "__no_such_folder__"
    else:
        target.mkdir(exist_ok=True)
        path.unlink()
        (target / "__init__.py").write_text(init, encoding="utf-8")
        for f, t in files.items():
            (target / f"{f}.py").write_text(t, encoding="utf-8")
    # rewrite importers
    where = {n: f"{base_mod}.{rename[s]}" for n, s in defined_in.items()}
    rewrite_importers(pkg_mod, where, rename, target)
    for f, t in files.items():
        print(f, len(t.splitlines()))


def rewrite_importers(pkg_mod: str, where: dict[str, str], rename: dict[str, str], target: Path) -> None:
    parent, leaf = pkg_mod.rsplit(".", 1)
    hits = subprocess.run(["git", "grep", "--untracked", "-l", "-E", rf"{re.escape(pkg_mod)}|from {re.escape(parent)} import .*\b{leaf}\b|from {re.escape(parent)} import \([[:space:]]*$", "--", "idleonwikibot", "tests", "docs", "*.md", "*.toml"], capture_output=True, text=True).stdout.split()
    report: list[str] = []
    for f in hits:
        p = Path(f)
        if not p.exists() or p.is_relative_to(target):
            continue
        t = p.read_text(encoding="utf-8")
        new = rewrite_from(t, pkg_mod, where, report, f)
        # dotted strings pkg_mod.Name
        def dotted(m):
            name = m.group(1)
            if name in where:
                return f"{where[name]}.{name}"
            report.append(f"{f}: dotted {pkg_mod}.{name} not a defined name")
            return m.group(0)
        new = re.sub(rf"{re.escape(pkg_mod)}\.(\w+)", lambda m: m.group(0) if m.group(1) in rename.values() else dotted(m), new)
        new = rewrite_object(new, pkg_mod, where, report, f)
        if new != t:
            p.write_text(new, encoding="utf-8")
    for r in report:
        print("REPORT", r)


def rewrite_from(text: str, pkg_mod: str, where: dict[str, str], report: list[str], f: str) -> str:
    out = []
    pattern = re.compile(rf"^([ \t]*)from {re.escape(pkg_mod)} import (\([^)]*\)|[^\n]*)$", re.M)
    def repl(m):
        indent, names = m.group(1), m.group(2).strip("()")
        groups: dict[str, list[str]] = {}
        for part in [x.strip() for x in names.replace("\n", " ").split(",") if x.strip()]:
            if part.startswith("#"):
                continue
            base = part.split(" as ")[0].strip()
            if base not in where:
                report.append(f"{f}: imports {base}, not defined in the module")
                groups.setdefault(pkg_mod, []).append(part)
                continue
            groups.setdefault(where[base], []).append(part)
        return "\n".join(f"{indent}from {mod} import {', '.join(parts)}" for mod, parts in groups.items())
    return pattern.sub(repl, text)


def _bound(text: str) -> set[str]:
    """Every name the module binds in any scope: definitions, parameters, assignments, imports."""
    found: set[str] = set()
    for n in ast.walk(ast.parse(text)):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            found.add(n.name)
        elif isinstance(n, ast.arg):
            found.add(n.arg)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            found.add(n.id)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            found |= {(a.asname or a.name).split(".")[0] for a in n.names}
    return found


def rewrite_object(text: str, pkg_mod: str, where: dict[str, str], report: list[str], f: str) -> str:
    """`from parent import mod` users: `mod.Name` -> `Name`, imported from its submodule."""
    parent, leaf = pkg_mod.rsplit(".", 1)
    rx = re.compile(rf"^([ \t]*)from {re.escape(parent)} import (\([^)]*\)|[^\n]*)$", re.M)
    found = None
    for m in rx.finditer(text):
        parts = [x.strip() for x in m.group(2).strip("()").replace("\n", " ").split(",") if x.strip()]
        for part in parts:
            base, _, alias = part.partition(" as ")
            if base.strip() == leaf:
                found = (m, parts, part, (alias or base).strip())
    if not found:
        return text
    m, parts, part, name = found
    use = re.compile(rf"(?<![\w.]){re.escape(name)}\.(\w+)")
    names = sorted({u for u in use.findall(text) if u in where})
    taken = _bound(text)
    alias = {u: f"{leaf}_{u.lstrip('_')}" for u in names if u in taken}
    for u, a in alias.items():
        report.append(f"{f}: {name}.{u} is bound in the file; imported as {a}")
    body = use.sub(lambda x: alias.get(x.group(1), x.group(1)) if x.group(1) in where else x.group(0), text)
    start = body.find(m.group(0))
    rest = body[:start] + body[start + len(m.group(0)):]
    left = re.findall(rf"(?<![\w.\"'/]){re.escape(name)}\b(?!\.md)", rest)
    keep = [x for x in parts if x != part]
    lines = []
    if keep:
        lines.append(f"{m.group(1)}from {parent} import {', '.join(keep)}")
    groups: dict[str, list[str]] = {}
    for u in names:
        groups.setdefault(where[u], []).append(u)
    lines += [
        f"{m.group(1)}from {mod} import "
        + ", ".join(f"{u} as {alias[u]}" if u in alias else u for u in sorted(v))
        for mod, v in sorted(groups.items())
    ]
    if left:
        report.append(f"{f}: {name} still used as a module object {len(left)} times")
        lines.append(f"{m.group(1)}from {parent} import {part}")
    return body[:start] + "\n".join(lines) + body[start + len(m.group(0)):]


if __name__ == "__main__":
    main()
