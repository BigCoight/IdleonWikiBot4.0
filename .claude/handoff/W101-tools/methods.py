"""Outline a class's methods: span, which methods and module names each uses."""
import ast, sys
path, cls = sys.argv[1], sys.argv[2]
tree = ast.parse(open(path, encoding="utf-8").read())
mod_names = {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))} | {t.id for n in tree.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
c = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == cls)
methods = [m for m in c.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))]
names = {m.name for m in methods}
attrs = [m for m in c.body if not isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))]
print("class", c.lineno, c.end_lineno, "attrs:", [ast.unparse(a)[:60] for a in attrs][:12])
for m in methods:
    selfs = sorted({a.attr for a in ast.walk(m) if isinstance(a, ast.Attribute) and isinstance(a.value, ast.Name) and a.value.id == "self"})
    calls = [s for s in selfs if s in names]
    fields = [s for s in selfs if s not in names]
    mods = sorted({n.id for n in ast.walk(m) if isinstance(n, ast.Name)} & mod_names)
    deco = [ast.unparse(d) for d in m.decorator_list]
    print(f"{m.lineno:5}-{m.end_lineno:<5}{m.end_lineno-m.lineno+1:4} {m.name} {deco} self.{calls} fields{fields[:6]} mod{mods[:6]}")
