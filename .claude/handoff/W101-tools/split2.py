"""split2.py <src.py> <new.py>=<doc>=<name,name,...> ...: move top-level definitions into sibling
modules, then make every name another module of the set imports public (leading underscore
dropped; refused on a clash) and add the sibling imports. Run from the worktree root."""
import ast
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
src = Path(sys.argv[1])
groups = [arg.split("=", 2) for arg in sys.argv[2:]]
for new, doc, names in groups:
    path = src.parent / new
    if not path.exists():
        path.write_text(f'"""{doc}"""\n\nfrom __future__ import annotations\n', encoding="utf-8")
    if names:
        subprocess.run([sys.executable, str(HERE / "move_names.py"), str(src), str(path), *names.split(",")], check=True)
files = [src] + [src.parent / new for new, _, _ in groups]


def module(path: Path) -> str:
    return ".".join(path.with_suffix("").parts)


def bound(tree: ast.Module) -> set[str]:
    found = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            found.add(node.name)
        elif isinstance(node, ast.Assign):
            found |= {e.id for t in node.targets for e in ([t] if isinstance(t, ast.Name) else getattr(t, "elts", [])) if isinstance(e, ast.Name)}
        elif isinstance(node, (ast.AnnAssign, ast.TypeAlias)) and isinstance(getattr(node, "target", getattr(node, "name", None)), ast.Name):
            found.add((node.target if isinstance(node, ast.AnnAssign) else node.name).id)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            found |= {(a.asname or a.name).split(".")[0] for a in node.names}
    return found


def defined(tree: ast.Module) -> set[str]:
    return bound(ast.Module([n for n in tree.body if not isinstance(n, (ast.Import, ast.ImportFrom))], []))


def used(tree: ast.Module) -> set[str]:
    return {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)} | {
        m for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
        for m in re.findall(r"[A-Za-z_]\w*", n.value)}


text = {f: f.read_text(encoding="utf-8") for f in files}
trees = {f: ast.parse(t) for f, t in text.items()}
owner = {name: f for f in files for name in defined(trees[f])}
needs = {f: sorted((used(trees[f]) - bound(trees[f])) & {n for n, o in owner.items() if o != f}) for f in files}
crossing = sorted({n for f in files for n in needs[f] if n.startswith("_")})
rename = {}
everything = set()
for tree in trees.values():
    for node in ast.walk(tree):
        everything |= {getattr(node, key) for key in ("id", "name", "arg", "attr") if isinstance(getattr(node, key, None), str)}
    everything |= bound(tree)
for name in crossing:
    new = name.lstrip("_")
    if new in everything:
        new = f"{src.stem}_{new}"
    if new in everything:
        sys.exit(f"CLASH: {name} -> {new} is already a name here; rename by hand")
    rename[name] = new
users = set(subprocess.run(["git", "grep", "-l", "--untracked", "-E", "|".join(re.escape(module(f)) for f in files),
                            "--", "idleonwikibot", "tests"], capture_output=True, text=True).stdout.split())
for path in sorted(set(map(str, files)) | users):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in rename.items():
        t = re.sub(rf"\b{re.escape(old)}\b", new, t)
    if p in files:
        wanted = needs[p]
        by_mod: dict[str, list[str]] = {}
        for n in wanted:
            by_mod.setdefault(module(owner[n]), []).append(rename.get(n, n))
        tree = ast.parse(t)
        last = max(n.end_lineno for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom)))
        lines = t.splitlines(keepends=True)
        lines[last:last] = [f"from {m} import {', '.join(sorted(ns))}\n" for m, ns in sorted(by_mod.items())]
        t = "".join(lines)
    p.write_text(t, encoding="utf-8")
print("renamed:", rename)
print("files:", [str(f) for f in files], "users:", len(users))
