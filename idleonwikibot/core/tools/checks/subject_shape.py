"""Where a subject module departs from the shape every subject takes (`context/decisions/subject-pipeline.md`).

A subject declares its tables over repositories, one line each (``Table(<repository>, key=...)``), each
publishing its repository's row as it stands; joins, grouping, totals and game maths live in the
repositories, and validation in repositories and override claims. Read from each module's syntax tree
(the further shortcuts are :mod:`core.tools.checks.shortcuts`'):

- ``string rows``: a table drawn from a method named by a string;
- ``Any``: an ``Any`` in a row model's fields;
- ``validation``: ``needs(``, ``FactMissing``, ``raise``, or a raw ``load(`` of an override;
- ``cast``: an ``int(`` or ``float(`` call;
- ``regex``: a ``re.`` call;
- ``row model elsewhere``: a row model in a module that declares no subject;
- ``hand code``: a statement inside a function other than a ``Shown`` row's ``of``: counted by
  statement, so folding several functions into one large one does not hide it.
"""

from __future__ import annotations

import ast
from collections import Counter
from pathlib import Path

from idleonwikibot import paths

#: The calls a subject leaves to its Views, repositories and override claims.
VALIDATION_CALLS = frozenset({"needs", "load"})
CASTS = frozenset({"int", "float"})


def _name(node: ast.expr) -> str:
    return node.id if isinstance(node, ast.Name) else node.attr if isinstance(node, ast.Attribute) else ""


def _bases(node: ast.ClassDef) -> set[str]:
    return {_name(base.value if isinstance(base, ast.Subscript) else base) for base in node.bases}


def departures(source: str) -> Counter[str]:
    """How often a module departs from the shape, by kind."""
    tree = ast.parse(source)
    found: Counter[str] = Counter()
    classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
    rows = [node for node in classes if "Row" in _bases(node)]
    if rows and not any("Subject" in _bases(node) for node in classes):
        found["row model elsewhere"] += len(rows)
    for row in rows:
        found["Any"] += sum(1 for node in ast.walk(row) if isinstance(node, ast.Name) and node.id == "Any")
    shown = {id(item) for node in classes if "Shown" in _bases(node)
             for item in node.body if isinstance(item, ast.FunctionDef) and item.name == "of"}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and id(node) not in shown:
            found["hand code"] += sum(1 for inner in ast.walk(node) if isinstance(inner, ast.stmt)) - 1
    for node in ast.walk(tree):
        if isinstance(node, ast.Raise) or isinstance(node, ast.Name) and node.id == "FactMissing" and isinstance(node.ctx, ast.Load):
            found["validation"] += 1
        elif isinstance(node, ast.Call):
            called = _name(node.func)
            if called == "Table":
                rows_arg = node.args[0] if node.args else next((k.value for k in node.keywords if k.arg == "rows"), None)
                found["string rows"] += isinstance(rows_arg, ast.Constant) and isinstance(rows_arg.value, str)
            elif isinstance(node.func, ast.Name) and called in VALIDATION_CALLS:
                found["validation"] += 1
            elif isinstance(node.func, ast.Name) and called in CASTS:
                found["cast"] += 1
            elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == "re":
                found["regex"] += 1
    return +found


def scan(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every subject module that departs from the shape, by its path under the package."""
    package = package or paths.PACKAGE_ROOT
    out: dict[str, Counter[str]] = {}
    for file in sorted((package / "subjects").rglob("*.py")):
        found = departures(file.read_text(encoding="utf-8"))
        if found:
            out[file.relative_to(package).as_posix()] = found
    return out
