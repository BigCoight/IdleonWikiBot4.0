"""Outline a module for splitting: top-level parts, spans, internal references, external users."""
import ast
import re
import subprocess
import sys
from pathlib import Path

path = Path(sys.argv[1])
src = path.read_text(encoding="utf-8")
tree = ast.parse(src)
mod = ".".join(path.with_suffix("").parts)
names = {}
order = []
for node in tree.body:
    found = []
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        found = [node.name]
    elif isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        found = [t.id for t in targets if isinstance(t, ast.Name)]
    for n in found:
        names[n] = node
        order.append(n)
refs = {}
for n in order:
    node = names[n]
    used = {x.id for x in ast.walk(node) if isinstance(x, ast.Name)} | {
        x.attr for x in ast.walk(node) if isinstance(x, ast.Attribute)
    }
    refs[n] = sorted((used & set(names)) - {n})
users = {n: set() for n in order}
for n, r in refs.items():
    for x in r:
        users[x].add(n)
# external importers
out = subprocess.run(["git", "grep", "-n", "-E", rf"{re.escape(mod)}\b|from {re.escape(mod.rsplit('.',1)[0])} import .*\b{re.escape(mod.rsplit('.',1)[1])}\b", "--", "idleonwikibot", "tests", "docs"], capture_output=True, text=True).stdout
ext = {}
for line in out.splitlines():
    f = line.split(":", 1)[0]
    if f == path.as_posix():
        continue
    ext.setdefault(f, []).append(line.split(":", 2)[2].strip()[:160])
mode = sys.argv[2] if len(sys.argv) > 2 else "parts"
if mode == "parts":
    for n in order:
        node = names[n]
        span = (node.end_lineno or node.lineno) - node.lineno + 1
        print(f"{node.lineno:5}-{node.end_lineno:<5} {span:4} {n}  <- {sorted(users[n])[:8]}  -> {refs[n][:10]}")
print("EXTERNAL:")
for f, ls in sorted(ext.items()):
    print(" ", f, "|", " ;; ".join(ls)[:400])
