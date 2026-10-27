"""Names a file imports from a package that the same file also binds (any scope)."""
import ast, sys
pkg = sys.argv[1]
for f in sys.argv[2:]:
    t = ast.parse(open(f, encoding="utf-8").read())
    imp = {a.asname or a.name for n in ast.walk(t) if isinstance(n, ast.ImportFrom) and (n.module or "").startswith(pkg) for a in n.names}
    bound = set()
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bound.add(n.name)
        elif isinstance(n, ast.arg):
            bound.add(n.arg)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            bound.add(n.id)
    hit = sorted(imp & bound)
    if hit:
        print(f, hit)
