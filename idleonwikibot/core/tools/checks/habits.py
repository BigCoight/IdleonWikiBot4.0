"""The package's habits, counted: what the guard tests hold to a list that only shrinks.

Each function reads the package's syntax trees and returns the places of one habit
as ``"path:name"`` strings (or a count per file). Read-only.
"""

from __future__ import annotations

import ast
import re
from collections import Counter
from collections.abc import Iterator
from functools import cache
from pathlib import Path

from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

#: Folders whose modules are commands: they report, so they may print.
COMMAND_FOLDERS = ("core/cli", "core/tools")
#: The one module that may make a raw wiki call.
CLIENT_MODULES = ("core/wiki/client.py",)
#: Each layer and the layers it may not import, lowest first.
FORBIDDEN_IMPORTS: dict[str, tuple[str, ...]] = {
    "models": ("repos", "facts", "subjects", "core.wiki", "core.cli", "core.tools"),
    "repos": ("subjects", "core.wiki", "core.cli", "core.tools"),
    "facts": ("subjects", "core.wiki", "core.cli", "core.tools"),
    "subjects": ("core.cli", "core.tools"),
}
#: Methods reached without their name in a call: a library class's hook
#: (``log_message``, ``do_*``) and a method picked by ``getattr(self, f"_{kind}")``.
OVERRIDDEN = ("log_message", "_forin")


@cache
def _parsed(root: Path) -> tuple[tuple[str, Path, ast.Module], ...]:
    return tuple(
        (path.relative_to(root).as_posix(), path, ast.parse(path.read_text(encoding="utf-8")))
        for path in sorted(root.rglob("*.py"))
    )


def sources(root: Path = PACKAGE_ROOT) -> Iterator[tuple[str, Path, ast.Module]]:
    """Each module under ``root``: its path from the package, its file and its tree."""
    yield from _parsed(root)


def _dotted(rel: str) -> str:
    parts = rel.removesuffix(".py").split("/")
    return ".".join(["idleonwikibot", *(parts[:-1] if parts[-1] == "__init__" else parts)])


def _imports(tree: ast.Module, here: str) -> Iterator[tuple[ast.stmt, str, list[str]]]:
    """Each import of the tree: the statement, the absolute module and the names it takes."""
    package = _dotted(here).rsplit(".", 0 if here.endswith("__init__.py") else 1)[0]
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for one in node.names:
                yield node, one.name, []
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if node.level:
                base = package.split(".")[: len(package.split(".")) - node.level + 1]
                module = ".".join([*base, module] if module else base)
            yield node, module, [one.name for one in node.names]


def private_imports(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per file, the names it imports with a leading underscore from another module."""
    found: Counter[str] = Counter()
    for rel, _path, tree in sources(root):
        for _node, module, names in _imports(tree, rel):
            if module.startswith("idleonwikibot"):
                found[rel] += sum(1 for name in names if name.startswith("_") and not name.startswith("__"))
    return +found


def _layer(rel: str) -> str:
    return rel.split("/")[0]


def layer_breaks(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per ``file -> layer`` pair, the imports that reach a layer above the file's own."""
    found: Counter[str] = Counter()
    for rel, _path, tree in sources(root):
        banned = FORBIDDEN_IMPORTS.get(_layer(rel), ())
        for _node, module, _names in _imports(tree, rel):
            inside = module.removeprefix("idleonwikibot.")
            for layer in banned:
                if inside == layer or inside.startswith(layer.replace(".", "/") + ".") or inside.startswith(layer + "."):
                    found[f"{rel} -> {layer}"] += 1
    return found


def _calls(tree: ast.Module, name: str) -> int:
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == name)


def prints(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per file outside the command folders, its ``print()`` calls."""
    found: Counter[str] = Counter()
    for rel, _path, tree in sources(root):
        if not rel.startswith(COMMAND_FOLDERS) and rel != "__main__.py":
            found[rel] += _calls(tree, "print")
    return +found


def broad_excepts(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per file, its ``except Exception`` and bare ``except`` handlers."""
    found: Counter[str] = Counter()
    for rel, _path, tree in sources(root):
        for n in ast.walk(tree):
            if isinstance(n, ast.ExceptHandler) and (
                n.type is None or (isinstance(n.type, ast.Name) and n.type.id in ("Exception", "BaseException"))
            ):
                found[rel] += 1
    return +found


def raw_wiki_calls(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per file outside the client, its ``._call(`` uses: a client method is the one door."""
    found: Counter[str] = Counter()
    for rel, _path, tree in sources(root):
        if rel in CLIENT_MODULES:
            continue
        found[rel] += sum(
            1 for n in ast.walk(tree)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "_call"
        )
    return +found


def dead_functions(root: Path = PACKAGE_ROOT, tests: Path = REPO_ROOT / "tests") -> list[str]:
    """``path:name`` of each function defined in ``root`` whose name appears nowhere else.

    A name counts as reached when it occurs as a name, an attribute or an import,
    inside a string constant of the package, or after the constant start of an f-string
    (``f"_eval_{kind}"`` reaches every ``_eval_*``), in the package or the tests.
    """
    reached: set[str] = set()
    words: list[str] = []
    prefixes: set[str] = set()
    for base in (root, tests):
        for _rel, _path, module in _parsed(base):
            for n in ast.walk(module):
                if isinstance(n, ast.Name):
                    reached.add(n.id)
                elif isinstance(n, ast.Attribute):
                    reached.add(n.attr)
                elif isinstance(n, ast.alias):
                    reached.add(n.name.split(".")[-1])
                elif isinstance(n, ast.JoinedStr):
                    prefixes.update(
                        part.value for part in n.values
                        if isinstance(part, ast.Constant) and isinstance(part.value, str) and len(part.value) >= 3
                    )
                elif base == root and isinstance(n, ast.Constant) and isinstance(n.value, str) and len(n.value) < 4000:
                    words.append(n.value)
    blob = "\n".join(words)
    dead: list[str] = []
    for rel, _path, tree in sources(root):
        for n in ast.walk(tree):
            if not isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef):
                continue
            if n.decorator_list or n.name.startswith(("__", "do_")) or n.name in reached or n.name in OVERRIDDEN:
                continue
            if n.name in blob or any(n.name.startswith(one) for one in prefixes):
                continue
            dead.append(f"{rel}:{n.name}")
    return sorted(dead)


@cache
def code_lines(rel: str) -> tuple[tuple[int, str], ...]:
    """The lines of one module of the package that are code: docstrings and comments blanked."""
    path, tree = next((p, t) for r, p, t in sources() if r == rel)
    text = path.read_text(encoding="utf-8").splitlines()
    for node in ast.walk(tree):
        if isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            first = node.body[0] if node.body else None
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                for number in range(first.lineno, (first.end_lineno or first.lineno) + 1):
                    text[number - 1] = ""
    return tuple((number, line.split("  # ")[0]) for number, line in enumerate(text, start=1))


def pattern_hits(pattern: str, allowed: tuple[str, ...] = ()) -> Counter[str]:
    """Per file outside ``allowed``, the code lines matching ``pattern``."""
    expression = re.compile(pattern)
    found: Counter[str] = Counter()
    for rel, _path, _tree in sources():
        if rel not in allowed:
            found[rel] += sum(1 for _number, line in code_lines(rel) if expression.search(line))
    return +found
