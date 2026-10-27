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

from idleonwikibot.core.tools.checks import constants_scan, habits, review_measure
from idleonwikibot.core.tools.checks import known_failures as known_failures_list
from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

RATCHETS = Path(__file__).with_name("ratchets.toml")
KNOWN_FAILURES = REPO_ROOT / "tests" / "KNOWN_FAILURES.md"
#: Folders of ``facts/`` that hold no hand reader, and the files that hold none anywhere.
NOT_READERS = ("shapes",)
FACT_FILES_NOT_READERS = ("__init__.py", "registry.py")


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
    for rel, _path, tree in habits.sources(root):
        parts = rel.split("/")
        layer = "/".join(parts[:2]) if parts[0] == "core" and len(parts) > 2 else parts[0]
        found[layer] += sum(
            1 for n in ast.walk(tree)
            if (isinstance(n, ast.Name) and n.id == "Any") or (isinstance(n, ast.Attribute) and n.attr == "Any")
        )
    return +found


def long_functions(limit: int) -> int:
    """Functions over ``limit`` lines in the package and the tests."""
    trees = [tree for _rel, _path, tree in habits.sources(PACKAGE_ROOT)]
    trees += [ast.parse(path.read_text(encoding="utf-8")) for path in (REPO_ROOT / "tests").rglob("*.py")]
    return sum(
        1 for tree in trees for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef) and (n.end_lineno or n.lineno) - n.lineno + 1 > limit
    )


def hand_readers() -> int:
    """Python files under ``facts/`` outside the shapes: each reads the game by hand."""
    root = PACKAGE_ROOT / "facts"
    return sum(
        1 for p in root.rglob("*.py")
        if p.name not in FACT_FILES_NOT_READERS and p.relative_to(root).parts[0] not in NOT_READERS
    )


def pending_constants() -> int:
    return sum(1 for e in constants_scan.declared().values() if e.kind == "pending")


def ported_formulas() -> int:
    from idleonwikibot.repos._core.overrides import load

    return len(load("ported_rules").get("rule", []))


def known_failures() -> int:
    return known_failures_list.listed_count(KNOWN_FAILURES)


def held_rows() -> list[Row]:
    """The ratchets no other guard test holds."""
    held = limits()
    layers = any_per_layer()
    function_limit = _test_module("test_file_sizes").FUNCTION_LIMIT
    out = [
        Row(f"functions over {function_limit} lines", long_functions(function_limit), held["long_functions"]),
        Row("pending constants", pending_constants(), held["pending_constants"]),
        Row("ported formulas", ported_formulas(), held["ported_formulas"]),
        Row("hand-written fact readers", hand_readers(), held["hand_readers"]),
        Row("known failures on main", known_failures(), held["known_failures"]),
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
