"""The numbers the ratchets hold, each beside its limit.

A row is ``(name, measured, limit)``. The limits of the older ratchets are the
exception lists in the guard tests; the rest are in ``ratchets.toml`` beside this
module. Every limit only moves down: ``tests/test_ratchets.py`` fails a measured
number above its limit, and one below it (lower the limit).
"""

from __future__ import annotations

import ast
import importlib.util
import tomllib
from collections import Counter
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from types import ModuleType

from idleonwikibot.core.tools.checks import (
    constants_scan,
    habits,
    review_measure,
    scan,
    shortcuts,
)
from idleonwikibot.core.tools.checks import known_failures as known_failures_list
from idleonwikibot.core.tools.move_places.plan import READER, one_module_folders
from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

RATCHETS = Path(__file__).with_name("ratchets.toml")
KNOWN_FAILURES = REPO_ROOT / "tests" / "KNOWN_FAILURES.md"
#: Folders of ``facts/`` that hold no hand reader, and the files that hold none anywhere.
NOT_READERS = ("shapes",)
FACT_FILES_NOT_READERS = ("__init__.py", "registry.py")
#: The rules seam's declaration (`core/extract/rule_expressions.py`), and a fact's.
RULES_FACT = "rules_fact"
FACT = "Fact"


@dataclass(frozen=True)
class Row:
    name: str
    measured: int
    limit: int

    @property
    def holds(self) -> bool:
        return self.measured <= self.limit

    @property
    def loose(self) -> bool:
        return self.measured < self.limit


def _test_module(name: str) -> ModuleType:
    """A guard test module, loaded by path: its exception list is the limit."""
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / "tests" / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@cache
def limits() -> dict[str, int]:
    return {str(k): int(v) for k, v in tomllib.loads(RATCHETS.read_text(encoding="utf-8"))["limit"].items()}


def any_per_layer(root: Path = PACKAGE_ROOT) -> Counter[str]:
    """Uses of ``Any`` per top-level folder (``core`` split by its second folder)."""
    found: Counter[str] = Counter()
    for one in scan.scan(root):
        parts = one.rel.split("/")
        layer = "/".join(parts[:2]) if parts[0] == "core" and len(parts) > 2 else parts[0]
        found[layer] += one.facts.any_uses
    return +found


def long_functions(limit: int) -> int:
    """Functions over ``limit`` lines in the package and the tests."""
    return sum(
        1 for root in (PACKAGE_ROOT, REPO_ROOT / "tests") for one in scan.scan(root)
        for function in one.facts.functions if function.span > limit
    )


def hand_readers() -> int:
    """The facts read by hand: each file under ``facts/`` outside the shapes that holds a fact read
    by a function (:func:`_reads_by_hand`), and each one-off shape (``facts/shapes/one/``, or one
    moved beside its fact as ``<name>_reader``) whose ``__call__`` hands its work to a private
    reader of its own (``return _read(node, source)``)."""
    root = PACKAGE_ROOT / "facts"
    files = sum(
        1 for p in root.rglob("*.py")
        if p.name not in FACT_FILES_NOT_READERS and p.relative_to(root).parts[0] not in NOT_READERS
        and not p.stem.endswith(READER) and _reads_by_hand(p)
    )
    shapes = [*(root / "shapes" / "one").glob("*.py"), *root.rglob(f"*{READER}.py")]
    return files + sum(_delegating_shapes(p) for p in shapes)


def _delegating_shapes(path: Path) -> int:
    """The classes of a shape module whose ``__call__`` returns a call to a private function."""
    found = 0
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if not isinstance(node, ast.ClassDef):
            continue
        calls = [one for one in node.body if isinstance(one, ast.FunctionDef) and one.name == "__call__"]
        returned = [one.value for call in calls for one in ast.walk(call) if isinstance(one, ast.Return)]
        found += any(isinstance(one, ast.Call) and isinstance(one.func, ast.Name) and one.func.id.startswith("_")
                     for one in returned)
    return found


def _reads_by_hand(path: Path) -> bool:
    """Whether a facts file reads the game by hand: a fact whose ``read=`` is a function, not a
    shape (``Pieces(...)``, ``Join(...)``), or code with no fact declared through a shape or the
    rules seam (``rules_fact(...)``). A module that only defines types reads nothing."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    declared = [node for node in ast.walk(tree) if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id in (FACT, RULES_FACT)]
    if declared:
        return any(one.func.id == FACT and not isinstance(_read_of(one), ast.Call) for one in declared
                   if isinstance(one.func, ast.Name))
    return any(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) for node in tree.body)


def _read_of(call: ast.Call) -> ast.expr | None:
    return next((one.value for one in call.keywords if one.arg == "read"), None)


def pending_constants() -> int:
    return sum(1 for e in constants_scan.declared().values() if e.kind == "pending")


def ported_formulas() -> int:
    from idleonwikibot.repos._core.overrides import load

    return len(load("ported_rules").get("rule", []))


def known_failures() -> int:
    return known_failures_list.listed_count(KNOWN_FAILURES)


#: The shortcut ratchets' names, in the order :func:`shortcuts.totals` gives them.
SHORTCUT_ROWS = ("subject shortcuts", "repository shortcuts")


def held_rows() -> list[Row]:
    """The ratchets no other guard test holds."""
    held = limits()
    layers = any_per_layer()
    function_limit = _test_module("test_file_sizes").FUNCTION_LIMIT
    out = [
        Row(f"functions over {function_limit} lines", long_functions(function_limit), held["long_functions"]),
        Row("pending constants", pending_constants(), held["pending_constants"]),
        Row("folders holding one module", len(one_module_folders()), held["one_module_folders"]),
        Row("ported formulas", ported_formulas(), held["ported_formulas"]),
        Row("hand-written fact readers", hand_readers(), held["hand_readers"]),
        Row("known failures on main", known_failures(), held["known_failures"]),
        *(Row(name, found, held[key]) for (key, found), name in zip(shortcuts.totals().items(), SHORTCUT_ROWS, strict=True)),
    ]
    for layer in sorted(set(layers) | {k.removeprefix("any:") for k in held if k.startswith("any:")}):
        out.append(Row(f"Any in {layer}", layers.get(layer, 0), held.get(f"any:{layer}", 0)))
    return out


def listed_rows() -> list[Row]:
    """The ratchets whose limit is an exception list in a guard test."""
    sizes = _test_module("test_file_sizes")
    habit = _test_module("test_package_habits")
    ident = _test_module("test_identical_functions")
    return [
        Row("files over 400 lines", sum(1 for n in sizes._lengths().values() if n > sizes.LIMIT), len(sizes.EXCEPTIONS)),
        Row("identical-function groups", len(review_measure.repeated()), len(ident.EXCEPTIONS)),
        Row("private imports", sum(habits.private_imports().values()), sum(habit.PRIVATE_IMPORTS.values())),
        Row("layer breaks", sum(habits.layer_breaks().values()), sum(habit.LAYER_BREAKS.values())),
    ]


def rows() -> list[Row]:
    return listed_rows() + held_rows()


def render(found: list[Row]) -> str:
    width = max(len(r.name) for r in found)
    lines = [f"{'ratchet':<{width}}  measured  limit"]
    lines += [f"{r.name:<{width}}  {r.measured:>8}  {r.limit:>5}{'' if r.holds else '  OVER'}" for r in found]
    return "\n".join(lines)
