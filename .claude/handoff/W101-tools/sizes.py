"""Rewrite tests/test_file_sizes.py EXCEPTIONS to the tree: drop rows at or under 400, lower shrunk rows; report growth and new long files."""
import re
from pathlib import Path
p = Path("tests/test_file_sizes.py")
t = p.read_text(encoding="utf-8")
m = re.search(r"EXCEPTIONS: dict\[str, int\] = \{\n(.*?)\n\}", t, re.S)
rows = dict(re.findall(r'"([^"]+)": (\d+),', m.group(1)))
import importlib.util as _u; _s = _u.spec_from_file_location("fs", "tests/test_file_sizes.py"); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
lengths = {}
for top in ("idleonwikibot", "tests"):
    for f in Path(top).rglob("*.py"):
        lengths[f.as_posix()] = _m.length(f.read_text(encoding="utf-8"))
new = {}
bad = []
for name, listed in rows.items():
    n = lengths.get(name, 0)
    if n > 400:
        if n > int(listed):
            bad.append(f"GREW {name} {listed}->{n}")
        new[name] = min(n, int(listed))
for name, n in lengths.items():
    if n > 400 and name not in rows:
        bad.append(f"NEW LONG {name} {n}")
body = "\n".join(f'    "{k}": {v},' for k, v in sorted(new.items()))
p.write_text(t[: m.start(1)] + body + t[m.end(1):], encoding="utf-8")
print(f"rows {len(rows)} -> {len(new)}")
for b in bad:
    print(b)
