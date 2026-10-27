"""mixin_decl.py <host.py> <mixin.py>...: give each mixin (a plain class split out of the host's
repository class) a TYPE_CHECKING block declaring the host's fields and the methods it calls
that it does not define, with the imports those declarations need. The mixin's own field
annotations are dropped: the host keeps them for the loader."""
import ast
import re
import sys
from pathlib import Path

host_path, mixins = Path(sys.argv[1]), [Path(one) for one in sys.argv[2:]]
CORE = Path("idleonwikibot/repos/_core")
SOURCES = [host_path, *mixins, CORE / "drop_tables.py", CORE / "repository_facts.py", CORE / "base.py",
           CORE / "repository_rows.py", CORE / "repository_sections.py"]


def parsed(path: Path) -> tuple[str, ast.Module]:
    text = path.read_text(encoding="utf-8")
    return text, ast.parse(text)


host_text, host_tree = parsed(host_path)
host_cls = next(n for n in host_tree.body if isinstance(n, ast.ClassDef) and any(
    isinstance(b, ast.Subscript) for b in n.bases))
fields = {n.target.id: ast.get_source_segment(host_text, n.annotation)
          for n in host_cls.body if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name)}
fields.setdefault("version", "Version")


def importer(tree: ast.Module, text: str) -> dict[str, str]:
    found = {}
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module and node.module != "__future__":
            for alias in node.names:
                found[alias.asname or alias.name] = f"from {node.module} import {alias.name}" + (
                    f" as {alias.asname}" if alias.asname else "")
    return found


imports_of = {}
methods = {}
for path in SOURCES:
    text, tree = parsed(path)
    imports_of.update({k: v for k, v in importer(tree, text).items() if k not in imports_of})
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name not in methods:
            stub = ast.FunctionDef(node.name, node.args, [ast.Expr(ast.Constant(...))], [], node.returns,
                                   type_params=getattr(node, "type_params", []))
            methods[node.name] = ast.unparse(ast.fix_missing_locations(stub)).replace("\n    ...", " ...")
imports_of.setdefault("Version", "from idleonwikibot.repos._core.version import Version")
for path in mixins:
    text, tree = parsed(path)
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef))
    own = {n.name for n in cls.body if isinstance(n, ast.FunctionDef)}
    used = sorted({n.attr for n in ast.walk(cls) if isinstance(n, ast.Attribute)
                   and isinstance(n.value, ast.Name) and n.value.id == "self"} - own)
    lines = text.split("\n")
    for node in sorted((n for n in cls.body if isinstance(n, ast.AnnAssign)), key=lambda n: n.lineno, reverse=True):
        del lines[node.lineno - 1 : node.end_lineno]
    text = "\n".join(lines)
    decl, names = [], set()
    for name in used:
        if name in fields:
            decl.append(f"        {name}: {fields[name]}")
            names |= set(re.findall(r"[A-Za-z_]\w*", fields[name]))
        elif name in methods:
            decl.append(f"        {methods[name]}")
            names |= {n.id for n in ast.walk(ast.parse(methods[name])) if isinstance(n, ast.Name)}
        else:
            print(f"{path.name}: self.{name} is neither a host field nor a known method")
    wanted = sorted({imports_of[n] for n in names if n in imports_of and not re.search(
        rf"^{re.escape(imports_of[n])}$", text, re.M)})
    block = "\n    if TYPE_CHECKING:\n" + "\n".join(decl) + "\n"
    text = re.sub(rf'(class {cls.name}:\n    """(?:[^"]|"(?!""))*"""\n)\n*', lambda m: m.group(1) + block + "\n", text, count=1)
    text = text.replace("from __future__ import annotations\n", "from __future__ import annotations\n\nfrom typing import TYPE_CHECKING\n", 1)
    tc = "\nif TYPE_CHECKING:\n" + "\n".join(f"    {one}" for one in wanted) + "\n" if wanted else ""
    text = re.sub(r"\n\n\nclass ", tc + "\n\nclass ", text, count=1)
    path.write_text(text, encoding="utf-8")
    print(path.name, len(decl), "declared")
