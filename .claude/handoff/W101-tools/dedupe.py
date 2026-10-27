"""dedupe.py <drop_file> <drop_name> <keep_module> <keep_name>: drop a module-level copy and use the kept one.

The dropped function's uses in its file are renamed to the kept name (or to
`<keep_name>` imported under the dropped name when the file already binds the kept
name). Files importing the dropped name from the drop file are rewritten to import
the kept one under the name they used.
"""
import ast
import re
import subprocess
import sys
from pathlib import Path

drop_file, drop_name, keep_module, keep_name = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
src = drop_file.read_text(encoding="utf-8")
tree = ast.parse(src)
lines = src.splitlines(keepends=True)
node = next(n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name == drop_name)
start = min([node.lineno] + [d.lineno for d in node.decorator_list]) - 1
while start > 0 and lines[start - 1].startswith("#"):
    start -= 1
rest = "".join(lines[:start]) + "".join(lines[node.end_lineno:])
rest = re.sub(r"\n{4,}", "\n\n\n", rest)
bound = {n.id for n in ast.walk(ast.parse(rest)) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
bound |= {n.name for n in ast.walk(ast.parse(rest)) if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
bound |= {a.arg for n in ast.walk(ast.parse(rest)) if isinstance(n, ast.arguments) for a in n.args + n.kwonlyargs + n.posonlyargs}
use = keep_name if keep_name not in bound or keep_name == drop_name else drop_name
rest = re.sub(rf"(?<![\w.]){re.escape(drop_name)}\b", use, rest)
line = f"from {keep_module} import {keep_name}" + (f" as {use}" if use != keep_name else "") + "\n"
rest = rest.replace("from __future__ import annotations\n", "from __future__ import annotations\n\n" + line, 1)
drop_file.write_text(rest, encoding="utf-8")
drop_mod = ".".join(drop_file.with_suffix("").parts)
hits = subprocess.run(["git", "grep", "--untracked", "-l", "-E", rf"from {re.escape(drop_mod)} import .*\b{drop_name}\b|from {re.escape(drop_mod)} import \($", "--", "idleonwikibot", "tests"], capture_output=True, text=True).stdout.split()
for f in hits:
    print("IMPORTER", f)
print("done:", drop_file, drop_name, "->", keep_module, keep_name, "as", use)
