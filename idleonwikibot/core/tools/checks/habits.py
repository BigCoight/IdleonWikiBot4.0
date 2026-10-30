"""The package's habits, counted: what the guard tests hold to a list that only shrinks.

Each function reads the package's syntax trees and returns the places of one habit
as ``"path:name"`` strings (or a count per file). Read-only.
"""

from __future__ import annotations

import re
from collections import Counter
from functools import cache
from pathlib import Path

from idleonwikibot.core.tools.checks import scan
from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

#: Folders whose modules are commands: they report, so they may print.
COMMAND_FOLDERS = ("core/cli", "core/tools")
#: The one module that may make a raw wiki call.
CLIENT_MODULES = ("core/wiki/client.py",)
#: Each layer and the layers it may not import, lowest first.
FORBIDDEN_IMPORTS: dict[str, tuple[str, ...]] = {
    "models": ("repos", "facts", "views", "subjects", "core.wiki", "core.cli", "core.tools"),
    "repos": ("views", "subjects", "core.wiki", "core.cli", "core.tools"),
    "facts": ("views", "subjects", "core.wiki", "core.cli", "core.tools"),
    "views": ("subjects", "core.wiki", "core.cli", "core.tools"),
    "subjects": ("core.cli", "core.tools"),
}
#: Methods reached without their name in a call: a library class's hook
#: (``log_message``, ``do_*``) and a method picked by ``getattr(self, f"_{kind}")``.
OVERRIDDEN = ("log_message", "_forin")


def private_imports(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per file, the names it imports with a leading underscore from another module."""
    found: Counter[str] = Counter()
    for one in scan.scan(root):
        for module, names in one.facts.imports:
            if module.startswith("idleonwikibot"):
                found[one.rel] += sum(1 for name in names if name.startswith("_") and not name.startswith("__"))
    return +found


def _layer(rel: str) -> str:
    return rel.split("/")[0]


def layer_breaks(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per ``file -> layer`` pair, the imports that reach a layer above the file's own."""
    found: Counter[str] = Counter()
    for one in scan.scan(root):
        banned = FORBIDDEN_IMPORTS.get(_layer(one.rel), ())
        for module, _names in one.facts.imports:
            inside = module.removeprefix("idleonwikibot.")
            for layer in banned:
                if inside == layer or inside.startswith(layer.replace(".", "/") + ".") or inside.startswith(layer + "."):
                    found[f"{one.rel} -> {layer}"] += 1
    return found


def prints(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per file outside the command folders, its ``print()`` calls."""
    found: Counter[str] = Counter()
    for one in scan.scan(root):
        if not one.rel.startswith(COMMAND_FOLDERS) and one.rel != "__main__.py":
            found[one.rel] += one.facts.prints
    return +found


def broad_excepts(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per file, its ``except Exception`` and bare ``except`` handlers."""
    return +Counter({one.rel: one.facts.broad_excepts for one in scan.scan(root)})


def raw_wiki_calls(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Per file outside the client, its ``._call(`` uses: a client method is the one door."""
    return +Counter({one.rel: one.facts.raw_calls for one in scan.scan(root) if one.rel not in CLIENT_MODULES})


def dead_functions(root: Path = PACKAGE_ROOT, tests: Path = REPO_ROOT / "tests") -> list[str]:
    """``path:name`` of each function defined in ``root`` whose name appears nowhere else.

    A name counts as reached when it occurs as a name, an attribute or an import,
    inside a string constant of the package, or after the constant start of an f-string
    (``f"_eval_{kind}"`` reaches every ``_eval_*``), in the package or the tests.
    """
    reached: set[str] = set()
    prefixes: set[str] = set()
    for base in (root, tests):
        for one in scan.scan(base):
            reached |= one.facts.names
            prefixes |= one.facts.prefixes
    blob = "\n".join(word for one in scan.scan(root) for word in one.facts.words)
    dead: list[str] = []
    for one in scan.scan(root):
        for n in one.facts.functions:
            if n.decorated or n.name.startswith(("__", "do_")) or n.name in reached or n.name in OVERRIDDEN:
                continue
            if n.name in blob or any(n.name.startswith(prefix) for prefix in prefixes):
                continue
            dead.append(f"{one.rel}:{n.name}")
    return sorted(dead)


@cache
def code_lines(rel: str) -> tuple[tuple[int, str], ...]:
    """The lines of one module of the package that are code: docstrings and comments blanked."""
    one = next(one for one in scan.scan(PACKAGE_ROOT) if one.rel == rel)
    text = one.text.splitlines()
    for first, last in one.facts.docstrings:
        for number in range(first, last + 1):
            text[number - 1] = ""
    return tuple((number, line.split("  # ")[0]) for number, line in enumerate(text, start=1))


def pattern_hits(pattern: str, allowed: tuple[str, ...] = ()) -> Counter[str]:
    """Per file outside ``allowed`` (files, or folders ending in ``/``), the code lines matching ``pattern``."""
    expression = re.compile(pattern)
    found: Counter[str] = Counter()
    for one in scan.scan(PACKAGE_ROOT):
        if not one.rel.startswith(allowed):
            found[one.rel] += sum(1 for _number, line in code_lines(one.rel) if expression.search(line))
    return +found
