"""Conditional chains read arm by arm, the tests they make, and the ids they give.

A chain ``t1 ? a1 : t2 ? a2 : last`` is read by :class:`Ladder` as rows, each
test by one hole and each arm by another. A test of parts joined by ``&&`` is
read by :class:`AllOf`, each part by the first kind that reads it. An arm that
gives an id, or a family of ids a prefix and a drawn number spell, is read by
:class:`Family`.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.logic.canonical import Canon, and_parts, text
from idleonwikibot.facts.shapes.holes import HoleRefused
from idleonwikibot.facts.shapes.links import read_on


def read_with(hole: Any, node: Canon, source: bytes) -> Any:
    """What ``hole`` reads in ``node``: given the bundle where it reads the code as written."""
    reading = getattr(hole, "read_from", None)
    return reading(node, source) if reading is not None else hole.read(node)


def read_kind(kinds: tuple[tuple[str, Mapping[str, Any]], ...], node: Canon) -> dict[str, Any] | None:
    """The holes of the first ``(pattern, holes)`` that matches ``node`` and whose
    holes read, in the order the kind declares them; None where none does."""
    for wanted, holes in kinds:
        found = read_on(wanted, node, holes)
        if found is not None:
            return {name: found[name] for name in holes if name in found}
    return None


@dataclass(frozen=True, slots=True)
class AllOf:
    """A test whose parts, joined by ``&&``, are each read by the first of
    ``kinds`` -- ``(pattern, holes)`` -- that matches it and whose holes read:
    the parts' holes as one mapping, in the parts' order. A part no kind reads,
    or a hole two parts read, refuses."""

    kinds: tuple[tuple[str, Mapping[str, Any]], ...]

    def read(self, node: Canon) -> dict[str, Any]:
        found: dict[str, Any] = {}
        for part in and_parts(node):
            values = read_kind(self.kinds, part)
            if values is None:
                raise HoleRefused(f"`{text(part)[:80]}` is a test of another kind")
            if set(values) & set(found):
                raise HoleRefused(f"`{text(node)[:80]}` tests {sorted(set(values) & set(found))} twice")
            found.update(values)
        return found

    def describe(self) -> str:
        return "a test of " + ", ".join(wanted for wanted, _holes in self.kinds)


@dataclass(frozen=True, slots=True)
class Ladder:
    """A conditional chain read arm by arm, as rows: each arm's test read by
    ``test`` and its code by ``arm``, the two mappings merged in that order;
    the last arm by ``last`` (``arm`` where None), after ``closing``.
    ``.39 > R ? "A" : .4 > R ? "B" : "C"`` reads ``[{"below": 0.39, ...},
    {"below": 0.4, ...}, {"below": None, ...}]`` with ``closing=(("below",
    None),)``. Code that is no chain, or a test or arm they refuse, refuses."""

    test: Any
    arm: Any
    last: Any = None
    closing: tuple[tuple[str, Any], ...] = ()

    def read(self, node: Canon) -> list[dict[str, Any]]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        while node.kind == "ternary" and len(node.children) == 3:  # noqa: PLR2004 -- a test and two branches
            test, then, node = node.children
            rows.append({**read_with(self.test, test, source), **read_with(self.arm, then, source)})
        if not rows:
            raise HoleRefused(f"`{text(node)[:60]}` is no chain")
        return [*rows, {**dict(self.closing), **read_with(self.last or self.arm, node, source)}]

    def describe(self) -> str:
        return f"a chain of {self.test.describe()}"


@dataclass(frozen=True, slots=True)
class Pick:
    """One way a family's number is picked: named ``name``, its code matching
    ``pattern`` with ``holes``; the numbers run from ``first`` to ``last``, each
    a hole's name or a whole number, and the holes ``keeps`` names stay in the
    record."""

    name: str
    pattern: str
    holes: Mapping[str, Any]
    first: str | int
    last: str | int
    keeps: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class Family:
    """An id, or a family of ids a prefix and a number spell, as
    ``{"items": [...]}``: ``"X"`` reads ``["X"]``; ``"Prefix" + n`` reads
    ``Prefix<k>`` for each ``k`` from the first number to the last, with
    ``"pick"`` the name of the first of ``picks`` that reads ``n`` and the
    holes it keeps. Any other code refuses."""

    picks: tuple[Pick, ...] = ()

    def read(self, node: Canon) -> dict[str, Any]:
        if node.kind == "str" and isinstance(node.value, str):
            return {"items": [node.value]}
        prefix = node.children[0] if node.kind == "binary" and node.label == "+" and len(node.children) == 2 else None  # noqa: PLR2004 -- a prefix and a number
        if prefix is None or prefix.kind != "str":
            raise HoleRefused(f"`{text(node)[:60]}` is not an id")
        for pick in self.picks:
            found = read_on(pick.pattern, node.children[1], pick.holes)
            if found is None:
                continue
            first, last = (found[end] if isinstance(end, str) else end for end in (pick.first, pick.last))
            items = [f"{prefix.value}{number}" for number in range(int(first), int(last) + 1)]
            return {"items": items, "pick": pick.name, **{name: found[name] for name in pick.keeps}}
        raise HoleRefused(f"`{text(node)[:60]}` picks its number another way")

    def describe(self) -> str:
        return "an id, or a family picked " + ", ".join(pick.name for pick in self.picks)
