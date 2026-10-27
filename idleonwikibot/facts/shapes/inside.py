"""Holes that read code inside the hole's code: every match of a pattern, as
rows, and one code read several ways.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.holes import HoleRefused
from idleonwikibot.facts.shapes.pattern import hold, matches, pattern


def read_hole(hole: Any, node: Canon, source: bytes, root: Node | None) -> Any:
    """What ``hole`` reads in ``node``: given the bundle's tree where it reads
    the code around it, the bundle where it reads the code as written."""
    around, reading = getattr(hole, "read_in", None), getattr(hole, "read_from", None)
    if around is not None:
        if root is None:
            raise HoleRefused("code around it, and no bundle tree was given")
        return around(node, source, root)
    return reading(node, source) if reading is not None else hole.read(node)


class Around:
    """A hole that reads the code around it (``read_in``), which the code alone cannot give."""

    __slots__ = ()

    def read(self, node: Canon) -> Any:
        raise HoleRefused(f"`{text(node)[:60]}` is read in the bundle's tree")

    def describe(self) -> str:
        return "the code around it"


def laid_out(values: Mapping[str, Any], spread: tuple[str, ...]) -> dict[str, Any]:
    """``values`` in order, the mapping each name in ``spread`` holds laid in its place."""
    return {key: value for name, read in values.items()
            for key, value in (read.items() if name in spread else [(name, read)])}


@dataclass(frozen=True, slots=True)
class Every(Around):
    """The holes of every code inside this code that matches ``pattern`` (or the
    first of several alternatives that does) and whose holes read, as rows in
    the code's order: each row's holes in the order ``holes`` declares them, the
    mapping each hole ``spread`` names laid in. A local the pattern names is one
    local across the rows. Fewer than ``least`` rows refuses."""

    pattern: str | tuple[str, ...]
    holes: Mapping[str, Any]
    spread: tuple[str, ...] = ()
    least: int = 1

    def read_in(self, node: Canon, source: bytes, root: Node) -> list[dict[str, Any]]:
        wanted = [pattern(one) for one in ((self.pattern,) if isinstance(self.pattern, str) else self.pattern)]
        rows: list[dict[str, Any]] = []
        for one in sorted(node.walk(), key=lambda one: (one.start, -one.end)):
            row = self._row(wanted, one, source, root)
            if row is not None:
                rows.append(row)
        if len(rows) < self.least:
            raise HoleRefused(f"`{text(node)[:60]}` holds {len(rows)} of {self.describe()}, fewer than {self.least}")
        return rows

    def _row(self, wanted: list[Canon], node: Canon, source: bytes, root: Node) -> dict[str, Any] | None:
        for one in wanted:
            for binding in matches(one, node):
                try:
                    values = {name: read_hole(self.holes[name], binding[name], source, root) for name in self.holes}
                except HoleRefused:
                    continue
                hold(binding)
                return laid_out(values, self.spread)
        return None

    def describe(self) -> str:
        return f"every {self.pattern if isinstance(self.pattern, str) else self.pattern[0]}"


@dataclass(frozen=True, slots=True)
class Readings(Around):
    """The code read by each of ``holes``, as one mapping in their order, the
    mapping each hole ``spread`` names laid in."""

    holes: Mapping[str, Any]
    spread: tuple[str, ...] = ()

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Any]:
        return laid_out({name: read_hole(hole, node, source, root) for name, hole in self.holes.items()}, self.spread)

    def describe(self) -> str:
        return "the code read as " + ", ".join(self.holes)
