"""Conditional chains read arm by arm, the tests they make, and the ids they give.

A tree of draws ``p > random.randomFloat() ? left : right`` is read by
:class:`Draws` as each leaf's chance; the first code of a run that a hole reads,
by :class:`FirstOf`.

A chain ``t1 ? a1 : t2 ? a2 : last`` is read by :class:`Ladder` as rows, each
test by one hole and each arm by another. A test of parts joined by ``&&`` is
read by :class:`AllOf`, each part by the first kind that reads it. An arm that
gives an id, or a family of ids a prefix and a drawn number spell, is read by
:class:`Family`.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, and_parts, text
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType, Number
from idleonwikibot.facts.shapes.inside import read_hole
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.facts.shapes.values import decimal, number, table


def read_kind(kinds: tuple[tuple[str, Mapping[str, HoleType]], ...], node: Canon) -> dict[str, Json] | None:
    """The holes of the first ``(pattern, holes)`` that matches ``node`` and whose
    holes read, in the order the kind declares them; None where none does."""
    for wanted, holes in kinds:
        found = read_on(wanted, node, holes)
        if found is not None:
            return {name: found[name] for name in holes if name in found}
    return None


def keyed_rows(rows: list[dict[str, Json]], key: str) -> dict[str, Json]:
    """``rows`` as a mapping from ``key``'s value to the row's other hole, or the
    rest of the row where it has several.

    Raises:
        HoleRefused: If a key is read twice.
    """
    found: dict[str, Json] = {}
    for row in rows:
        name = str(row[key])
        if name in found:
            raise HoleRefused(f"{key} {name} is read twice")
        rest = {k: v for k, v in row.items() if k != key}
        found[name] = next(iter(rest.values())) if len(rest) == 1 else rest
    return found


@dataclass(frozen=True, slots=True)
class AllOf:
    """A test whose parts, joined by ``&&``, are each read by the first of
    ``kinds`` -- ``(pattern, holes)`` -- that matches it and whose holes read:
    the parts' holes as one mapping, in the parts' order. A part no kind reads,
    or a hole two parts read, refuses."""

    kinds: tuple[tuple[str, Mapping[str, HoleType]], ...]

    def read(self, node: Canon) -> dict[str, Json]:
        found: dict[str, Json] = {}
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

    test: HoleType
    arm: HoleType
    last: HoleType | None = None
    closing: tuple[tuple[str, Json], ...] = ()
    #: With ``into``, the rows go under that name, the last arm's mapping laid
    #: in beside them; with ``keyed`` too, the rows are a mapping from that
    #: hole's value to the row's other hole (or the rest of the row).
    into: str | None = None
    keyed: str | None = None
    #: The fewest rows; with ``stop``, a test ``test`` refuses ends the rows
    #: and the code from it is the last arm; with ``rows_after``, the rows go
    #: after the last arm's mapping.
    least: int = 1
    stop: bool = False
    rows_after: bool = False

    def read(self, node: Canon) -> Json:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> Json:
        rows: list[dict[str, Json]] = []
        while node.kind == "ternary" and len(node.children) == 3:  # noqa: PLR2004 -- a test and two branches
            try:
                tested = read_hole(self.test, node.children[0], source)
            except HoleRefused:
                if not self.stop:
                    raise
                break
            rows.append({**table(tested), **table(read_hole(self.arm, node.children[1], source))})
            node = node.children[2]
        if len(rows) < self.least:
            raise HoleRefused(f"`{text(node)[:60]}` is no chain")
        last = {**dict(self.closing), **table(read_hole(self.last or self.arm, node, source))}
        if self.into is None:
            return [*rows, last]
        laid: dict[str, Json] = {self.into: [*rows] if self.keyed is None else keyed_rows(rows, self.keyed)}
        return {**last, **laid} if self.rows_after else {**laid, **last}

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
    holes: Mapping[str, HoleType]
    first: str | int
    last: str | int
    keeps: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class Family:
    """An id, or a family of ids a prefix and a number spell, as
    ``{"items": [...]}``: ``"X"`` reads ``["X"]``; ``"Prefix" + n`` reads
    ``Prefix<k>`` for each ``k`` from the first number to the last, with
    ``"pick"`` the name of the first of ``picks`` that reads ``n`` and the
    holes it keeps. Other code refuses."""

    picks: tuple[Pick, ...] = ()

    def read(self, node: Canon) -> dict[str, Json]:
        if node.kind == "str" and isinstance(node.value, str):
            return {"items": [node.value]}
        prefix = node.children[0] if node.kind == "binary" and node.label == "+" and len(node.children) == 2 else None  # noqa: PLR2004 -- a prefix and a number
        if prefix is None or prefix.kind != "str":
            raise HoleRefused(f"`{text(node)[:60]}` is not an id")
        for pick in self.picks:
            found = read_on(pick.pattern, node.children[1], pick.holes)
            if found is None:
                continue
            first, last = (number(found, end) if isinstance(end, str) else end for end in (pick.first, pick.last))
            items: list[Json] = [f"{prefix.value}{number}" for number in range(int(first), int(last) + 1)]
            return {"items": items, "pick": pick.name, **{name: found[name] for name in pick.keeps}}
        raise HoleRefused(f"`{text(node)[:60]}` picks its number another way")

    def describe(self) -> str:
        return "an id, or a family picked " + ", ".join(pick.name for pick in self.picks)


#: A draw: ``p`` of ``p > random.randomFloat()``.
DRAW = ("$p > random.randomFloat()", {"p": Number()})


@dataclass(frozen=True, slots=True)
class Draws:
    """A tree of draws, ``p > random.randomFloat() ? left : right``, read as the
    chance of each key its leaves give: ``leaf`` reads a leaf's key, the chances
    of one key summed, in the order the leaves first give each key. Code that
    is no draw is one leaf, at chance 1. A leaf ``leaf`` refuses refuses."""

    leaf: HoleType

    def read(self, node: Canon) -> dict[str, Json]:
        return {**self.read_from(node, b"")}

    def read_from(self, node: Canon, source: bytes) -> dict[str, float]:
        out: dict[str, float] = {}
        self._walk(node, 1.0, out, source)
        return out

    def _walk(self, node: Canon, weight: float, out: dict[str, float], source: bytes) -> None:
        drawn = read_on(DRAW[0], node.children[0], DRAW[1]) if node.kind == "ternary" and len(node.children) == 3 else None  # noqa: PLR2004 -- a test and two branches
        if drawn is not None:
            self._walk(node.children[1], weight * number(drawn, "p"), out, source)
            self._walk(node.children[2], weight * (1 - number(drawn, "p")), out, source)
            return
        key = str(read_hole(self.leaf, node, source))
        out[key] = out.get(key, 0) + weight

    def describe(self) -> str:
        return "a tree of draws"


@dataclass(frozen=True, slots=True)
class FirstOf:
    """The first code of a run (a block, a sequence, or the code alone) that
    ``hole`` reads; none refuses."""

    hole: HoleType

    def read(self, node: Canon) -> Json:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> Json:
        for one in node.children if node.kind in {"block", "seq"} else (node,):
            try:
                return read_hole(self.hole, one, source)
            except HoleRefused:
                continue
        raise HoleRefused(f"`{text(node)[:60]}` holds no {self.hole.describe()}")

    def describe(self) -> str:
        return f"the first {self.hole.describe()}"


@dataclass(frozen=True, slots=True)
class Filled:
    """The mapping ``hole`` reads, each of ``defaults`` it leaves out given its
    value, laid out in ``order``: a curve one form writes without a term."""

    hole: HoleType
    defaults: tuple[tuple[str, Json], ...]
    order: tuple[str, ...]

    def read(self, node: Canon) -> dict[str, Json]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> dict[str, Json]:
        read = {**dict(self.defaults), **table(read_hole(self.hole, node, source))}
        return {name: read[name] for name in self.order}

    def describe(self) -> str:
        return str(self.hole.describe())


@dataclass(frozen=True, slots=True)
class Spans:
    """A chain of draws on one value, ``limit > draw ? arm : ...``, written as
    conditionals or as ``if``/``else``: the first such chain in the code, read
    as one row per arm, ``{**arm, "lower": the limit before, "upper": its
    limit}``, the last alternative from the last limit to 1. ``test`` reads a
    condition's ``limit`` (the first part of an ``&&``); ``arm`` reads an arm's
    mapping, None leaving the arm out. Code with no chain is one arm, 0 to 1."""

    test: str
    arm: HoleType

    def read(self, node: Canon) -> list[Json]:
        return self.read_from(node, b"")

    def read_from(self, node: Canon, source: bytes) -> list[Json]:
        chain = next((one for one in sorted(node.walk(), key=lambda one: one.start) if self._limit(one) is not None), None)
        if chain is None:
            whole = read_hole(self.arm, node, source)
            return [{**table(whole), "lower": 0.0, "upper": 1.0}] if whole is not None else []
        rows: list[dict[str, Json]] = []
        lower = 0.0
        while (upper := self._limit(chain)) is not None:
            if (read := read_hole(self.arm, chain.children[1], source)) is not None:
                rows.append({**table(read), "lower": lower, "upper": upper})
            lower, rest = upper, _alone(chain.children[2])
            if self._limit(rest) is None:
                if (read := read_hole(self.arm, rest, source)) is not None and rest.kind != "empty":
                    rows.append({**table(read), "lower": lower, "upper": 1.0})
                break
            chain = rest
        return [*rows]

    def _limit(self, node: Canon) -> float | None:
        if node.kind not in {"ternary", "if"} or len(node.children) != 3:  # noqa: PLR2004 -- a test and two branches
            return None
        found = read_on(self.test, and_parts(node.children[0])[0], {"limit": Number()})
        return decimal(found, "limit") if found is not None else None

    def describe(self) -> str:
        return f"a chain of draws {self.test}"


def _alone(node: Canon) -> Canon:
    """A block of one statement as that statement."""
    while node.kind == "block" and len(node.children) == 1:
        node = node.children[0]
    return node
