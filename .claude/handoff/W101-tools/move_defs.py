"""move_defs.py <from.py> <to.py> name...: move top-level definitions (with their leading comments)
between sibling modules, carrying the imports they use."""
import ast
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from split import import_lines, is_import, used  # noqa: E402

src, dst, names = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
t = src.read_text(encoding="utf-8")
lines = t.splitlines(keepends=True)
tree = ast.parse(t)
cut, moved, need = [], [], set()
for node in tree.body:
    bound = [node.name] if isinstance(node, (ast.FunctionDef, ast.ClassDef)) else [e.id for x in getattr(node, "targets", []) for e in ([x] if isinstance(x, ast.Name) else getattr(x, "elts", [])) if isinstance(e, ast.Name)] + ([node.target.id] if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) else [])
    if not set(bound) & set(names):
        continue
    a = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])]) - 1
    while a > 0 and lines[a - 1].startswith("#"):
        a -= 1
    cut.append((a, node.end_lineno))
    moved.append("".join(lines[a:node.end_lineno]).rstrip("\n"))
    need |= used(node)
keep = "".join(l for i, l in enumerate(lines) if not any(a <= i < b for a, b in cut))
keep = re.sub(r"\n{4,}", "\n\n\n", keep)
src.write_text(keep, encoding="utf-8")
imports = [n for n in tree.body if is_import(n) and not (isinstance(n, ast.ImportFrom) and n.module == "__future__")]
carried = []
dst_mod = ".".join(dst.with_suffix("").parts)
for node in imports:
    if isinstance(node, ast.ImportFrom) and node.module == dst_mod:
        continue
    carried += import_lines(node, need)
d = dst.read_text(encoding="utf-8")
marker = "from __future__ import annotations\n"
if carried and marker in d:
    d = d.replace(marker, marker + "\n" + "\n".join(carried) + "\n", 1)
d = d.rstrip("\n") + "\n\n\n" + "\n\n\n".join(moved) + "\n"
dst.write_text(d, encoding="utf-8")
print(f"moved {len(moved)}, carried {len(carried)} import lines")
