"""Move groups of a class's methods into a chain of mixin classes, one module each.

Usage: class_split.py <module.py> <plan.json>

plan = {"class": "RollReader",
        "mixins": [  # lowest first; each inherits the one before
            {"module": "values", "class": "_Values", "doc": "...",
             "fields": ["source: bytes", ...],      # annotations, on the first only
             "methods": ["_value", ...]}, ...]}

The class keeps what is not moved and inherits the last mixin. Each mixin module gets
`from __future__ import annotations`, the original module's imports filtered to what its
methods use, the module-level names of the original module it uses (imported from it),
and the mixin below it.
"""
from __future__ import annotations

import ast
import re
import json
import sys
from pathlib import Path

NL = chr(10)

sys.path.insert(0, str(Path(__file__).parent))
from split import import_lines, is_import, used  # noqa: E402


def main() -> None:
    path = Path(sys.argv[1])
    plan = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    lines = src.splitlines(keepends=True)
    mod = ".".join(path.with_suffix("").parts)
    pkg = mod.rsplit(".", 1)[0]
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == plan["class"])
    methods = {m.name: m for m in cls.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))}
    imports = [n for n in tree.body if is_import(n) and not (isinstance(n, ast.ImportFrom) and n.module == "__future__")]
    module_names = set()
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name != plan["class"]:
            module_names.add(n.name)
        elif isinstance(n, ast.Assign):
            module_names |= {t.id for t in n.targets if isinstance(t, ast.Name)}
        elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
            module_names.add(n.target.id)

    def span(m: ast.AST) -> tuple[int, int]:
        first = min([m.lineno] + [d.lineno for d in m.decorator_list]) - 1
        k = first - 1
        while k >= 0 and (lines[k].strip().startswith("#") and lines[k].startswith("    ")):
            k -= 1
        start = k + 1
        return start, m.end_lineno

    removed: list[tuple[int, int]] = []
    previous = None
    for i, mixin in enumerate(plan["mixins"]):
        chosen = [methods[name] for name in mixin["methods"]]
        texts = []
        need: set[str] = set()
        for m in sorted(chosen, key=lambda x: x.lineno):
            a, b = span(m)
            removed.append((a, b))
            texts.append("".join(lines[a:b]).rstrip("\n"))
            need |= used(m)
        for f in mixin.get("fields", []):
            need |= used(ast.parse(f))
        head = [f'"""{mixin["doc"]}"""', "", "from __future__ import annotations", ""]
        for node in imports:
            head += import_lines(node, need)
        moved_here = mixin.get("move", [])
        moved_text = []
        for name in moved_here:
            node = next(
                n for n in tree.body
                if isinstance(n, (ast.Assign, ast.AnnAssign))
                and name in [t.id for t in ([n.target] if isinstance(n, ast.AnnAssign) else n.targets) if isinstance(t, ast.Name)]
            )
            a = node.lineno - 1
            while a > 0 and lines[a - 1].startswith("#"):
                a -= 1
            removed.append((a, node.end_lineno))
            moved_text.append("".join(lines[a:node.end_lineno]).rstrip(NL))
            need |= used(node)
        head += mixin.get("imports", [])
        given = {x.split(" as ")[-1].split()[-1] for x in mixin.get("imports", [])}
        shared = sorted((need & module_names) - set(moved_here) - given)
        if shared:
            head.append(f"from {mod} import " + ", ".join(shared))
        if plan.get("base"):
            if plan["base"].get("import"):
                head.append(plan["base"]["import"])
            base = f"({plan['base']['class']})" if plan["base"].get("class") else ""
            if mixin.get("inherits"):
                head.append(mixin["inherits"]["import"])
                base = f"({mixin['inherits']['class']})"
        else:
            if previous:
                head.append(f"from {pkg}.{previous['module']} import {previous['class']}")
            base = f"({previous['class']})" if previous else ""
        body = [f"class {mixin['class']}{base}:", f'    """{mixin["class_doc"]}"""', ""]
        body += [f"    {f}" for f in mixin.get("fields", [])]
        if mixin.get("fields"):
            body.append("")
        if mixin.get("extra"):
            body += mixin["extra"].split(NL) + [""]
        if moved_text:
            body = [(NL + NL).join(moved_text), "", "", *body]
        text = NL.join(head) + NL * 3 + NL.join(body) + NL + (NL + NL).join(texts) + NL
        (path.parent / f"{mixin['module']}.py").write_text(text, encoding="utf-8")
        print(mixin["module"], len(text.splitlines()))
        previous = mixin
    keep = []
    for idx, line in enumerate(lines):
        if any(a <= idx < b for a, b in removed):
            continue
        keep.append(line)
    out = "".join(keep)
    if plan.get("base"):
        added = ", ".join(m.get("use", m["class"]) for m in plan["mixins"])
        out, count = re.subn(rf"class {plan['class']}(\[[^\]]*\])?\(", lambda x: f"class {plan['class']}{x.group(1) or ''}({added}, ", out, count=1)
        if count == 0:
            out, count = re.subn(rf"class {plan['class']}(\[[^\]]*\])?:", lambda x: f"class {plan['class']}{x.group(1) or ''}({added}):", out, count=1)
        assert count == 1
        imports_added = "".join(f"from {pkg}.{m['module']} import {m['class'].split('[')[0]}{NL}" for m in plan["mixins"])
    else:
        old_head = f"class {plan['class']}:"
        assert out.count(old_head) == 1
        out = out.replace(old_head, f"class {plan['class']}({previous['class']}):", 1)
        imports_added = f"from {pkg}.{previous['module']} import {previous['class']}{NL}"
    out = re.sub(r"\n{4,}", NL * 3, out)
    marker = "from __future__ import annotations" + NL
    out = out.replace(marker, marker + NL + imports_added, 1)
    path.write_text(out, encoding="utf-8")


if __name__ == "__main__":
    main()
