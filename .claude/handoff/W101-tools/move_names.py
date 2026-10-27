"""move_names.py <src.py> <dst.py> name...: move top-level definitions to a sibling module and repoint
every `from <src> import ...` naming them (dst's own import of them is dropped)."""
import ast
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from split import bound_names, rewrite_from  # noqa: E402

src, dst, names = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
subprocess.run([sys.executable, str(Path(__file__).with_name("move_defs.py")), str(src), str(dst), *names], check=True)
src_mod = ".".join(src.with_suffix("").parts)
dst_mod = ".".join(dst.with_suffix("").parts)
where = {}
for node in ast.parse(src.read_text(encoding="utf-8")).body:
    for n in bound_names(node):
        where[n] = src_mod
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        for a in node.names:
            where.setdefault(a.asname or a.name, src_mod)
for n in names:
    where[n] = dst_mod
hits = subprocess.run(["git", "grep", "--untracked", "-l", "-E", re.escape(src_mod) + r"\b", "--", "idleonwikibot", "tests"], capture_output=True, text=True).stdout.split()
report: list[str] = []
for f in hits:
    p = Path(f)
    t = p.read_text(encoding="utf-8")
    new = rewrite_from(t, src_mod, where, report, f)
    if p == dst:
        new = re.sub(rf"^from {re.escape(dst_mod)} import [^\n]*\n", "", new, flags=re.M)
    if new != t:
        p.write_text(new, encoding="utf-8")
        print("rewrote", f)
for r in report:
    print("REPORT", r)
