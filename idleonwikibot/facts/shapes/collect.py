"""The collect shape: one pattern matched any number of times, its matches grouped.

``Collect`` reads a list the game writes as repeated code rather than as data:
each scene's spawns (``dummyMonsterTYPE = "fm_rat"`` in the scene's own
class), every talent cap a handler raises, every recipe a drop unlocks. Where
:class:`~facts.shapes.pieces.Pieces` refuses a piece that matches twice,
**any number of matches is the normal case here**, and a match is one entry.

A match whose holes do not read -- a string hole on computed code -- is not an
entry: ``dummyMonsterTYPE = e`` is the spawn helper's parameter, not a spawn.

**The matches are grouped by** ``by``: a hole's name groups by what that hole
read; :class:`Behaviour` by the behaviour class the match sits in;
:class:`Method` by the ``<behaviour>.<method>`` or block holding it. The groups
are in the order of their first match, and each group's entries in the code's
order.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    enclosing_behaviour,
    place_of,
)
from idleonwikibot.core.extract.facts import FactNotFound, Record, remembered
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.guards import BOUNDARIES, guards
from idleonwikibot.core.logic.canonical import text
from idleonwikibot.facts.shapes.dispatch import dispatch_key
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType
from idleonwikibot.facts.shapes.inside import guard_values, in_bundle, laid_out
from idleonwikibot.facts.shapes.pattern import holes_in, pattern
from idleonwikibot.facts.shapes.pieces import (
    Found,
    Scope,
    candidates,
    read_holes,
    scopes_of,
)

#: A match's identity: its span, then each held hole's name and spans.
type _Key = tuple[int | tuple[str, tuple[tuple[int, int], ...]], ...]


@dataclass(frozen=True, slots=True)
class Behaviour:
    """Group by the behaviour class a match sits in, named without ``prefix``;
    a match in no class of that prefix is no entry."""

    prefix: str = "scripts."


@dataclass(frozen=True, slots=True)
class Method:
    """Group by the ``<behaviour>.<method>`` holding a match, or the block's
    name where no behaviour does (:func:`core.extract.code_literals.place_of`)."""


#: What a collection is grouped by: a hole's name, or where a match sits.
type By = str | Behaviour | Method | None


@dataclass(frozen=True, slots=True)
class Entry:
    """One match: where it is, what its holes read, and the group it is in."""

    found: Found
    group: str | None


@dataclass(frozen=True, eq=False)
class Collect:
    """A pattern read everywhere the anchor's scopes reach, as one record.

    Compared and hashed as itself, as a reader function is.

    Raises:
        ValueError: At declaration, if a hole has no type or a type no hole, or
            ``by`` names no hole.
    """

    #: The pattern, or alternatives each read as the same entry.
    patterns: str | tuple[str, ...]
    holes: Mapping[str, HoleType]
    #: Where to look; several anchors' scopes are searched together. None
    #: looks in the node the fact is pointed at.
    anchor: Scope = None
    by: By = None
    #: The fewest entries a build may have before the fact refuses.
    least: int = 1
    #: The whole match read as one more hole, by its name and type: what a
    #: pattern cannot name part by part (an ``&&`` run of any length). A match
    #: it refuses is no entry.
    whole: tuple[str, HoleType] | None = None
    #: Tests a match must be guarded by, each a pattern with its holes: an
    #: ``if``, ``&&`` or conditional on the way to it, or the condition of a loop
    #: holding it (:func:`guarded_by`). A match one test finds no guard for is
    #: no entry; each test's holes join the entry's.
    tests: tuple[tuple[str, Mapping[str, HoleType]], ...] = ()
    #: With ``tests``, a match a test guards nowhere refuses the fact, rather
    #: than being no entry.
    guarded: bool = False
    #: Tests read as ``tests`` are, whose holes read None where no guard is one.
    optional: tuple[tuple[str, Mapping[str, HoleType]], ...] = ()
    #: Tests read in every guard that is one, each hole as the list of its values.
    gathered: tuple[tuple[str, Mapping[str, HoleType]], ...] = ()
    #: Each entry's holes in this order, where given.
    order: tuple[str, ...] = ()
    #: Holes whose mapping is laid into the entry in the hole's place.
    spread: tuple[str, ...] = ()
    #: The one entry, not a list: more or fewer refuses.
    one: bool = False
    #: Each entry also reads ``key`` and ``unless``: the dispatch key it sits
    #: under and the other parameters' values that skip it
    #: (:func:`facts.shapes.dispatch.dispatch_key`).
    keyed: bool = False
    #: The record from the entries: ``{group: [values, ...]}`` where ``by`` is
    #: set, else ``[values, ...]``; None is that itself.
    record: Callable[[Json], Json] | None = field(default=None)

    def __post_init__(self) -> None:
        named = {name for one in self.alternatives() for name in holes_in(pattern(one))}
        guards = (*self.tests, *self.optional, *self.gathered)
        named |= {name for test, _holes in guards for name in holes_in(pattern(test))}
        typed = set(self.holes) | {name for _test, holes in guards for name in holes}
        untyped = sorted(named - typed)
        unused = sorted(set(self.holes) - named)
        if untyped or unused:
            raise ValueError(f"holes without a type: {untyped}; types without a hole: {unused}")
        if isinstance(self.by, str) and self.by not in named:
            raise ValueError(f"by={self.by!r} is no hole")

    def alternatives(self) -> tuple[str, ...]:
        return (self.patterns,) if isinstance(self.patterns, str) else self.patterns

    def __call__(self, node: Node, source: bytes) -> Json:
        with in_bundle(node):
            grouped = self.grouped(self.entries(node, source))
        return self.record(grouped) if self.record is not None else grouped

    def entries(self, node: Node, source: bytes) -> list[Entry]:
        """Every match, in the code's order, with its group.

        Raises:
            FactNotFound: If the anchor is in no function, or fewer than
                ``least`` matches read.
        """
        trees = scopes_of(node, source, self.anchor)
        if not trees and self.least == 0:
            return []
        if not trees:
            raise FactNotFound(f"{self.anchor} is in no function of this build")
        found: dict[_Key, Found] = {}
        refused: list[str] = []
        for one in self.alternatives():
            matched, why = candidates(pattern(one), self.holes, trees, source)
            refused.extend(why)
            for match in matched:
                if self.whole is not None:
                    name, hole = self.whole
                    try:
                        value = read_holes({name: match.node}, {name: hole}, source)[name]
                    except HoleRefused as error:
                        refused.append(str(error))
                        continue
                    match = Found(match.node, {**match.values, name: value}, {**match.spans, name: ((match.node.start, match.node.end),)})
                # One entry per match: a run of statements a pattern matches twice
                # is two, while alternatives reading the same code are one.
                found.setdefault((match.node.start, match.node.end, *sorted(
                    (name, spans) for name, spans in match.spans.items() if name in self.holes)), match)
        root = _root(node)
        if self.tests or self.optional or self.gathered:
            tested = {span: self._tested(match, root, source) for span, match in found.items()}
            unguarded = [match for span, match in found.items() if tested[span] is None]
            if self.guarded and unguarded:
                raise FactNotFound(f"`{text(unguarded[0].node)[:80]}` sits under no guard the tests name")
            found = {span: one for span, one in tested.items() if one is not None}
        listed = [found[span] for span in sorted(found)]
        prototypes = (
            remembered(("prototypes", root.start_byte, root.end_byte), lambda: behaviour_prototypes(root, source))
            if isinstance(self.by, Behaviour | Method) else {}
        )
        if self.keyed:
            listed = [self._keyed(one, root, source) for one in listed]
        entries = [Entry(one, self._group(one, root, prototypes, source)) for one in listed]
        entries = [one for one in entries if one.group is not None or self.by is None]
        if self.spread:
            entries = [Entry(Found(one.found.node, laid_out(one.found.values, self.spread), one.found.spans), one.group)
                       for one in entries]
        if len(entries) < self.least:
            reason = f"; a match refused: {refused[0]}" if refused else ""
            raise FactNotFound(f"{len(entries)} matches, fewer than {self.least}{reason}")
        return entries

    def _keyed(self, match: Found, root: Node, source: bytes) -> Found:
        at = root.descendant_for_byte_range(match.node.start, match.node.end)
        key, unless = dispatch_key(at, source) if at is not None else (None, [])
        return Found(match.node, {**match.values, "key": key, "unless": [*unless]}, match.spans)

    def _tested(self, match: Found, root: Node, source: bytes) -> Found | None:
        """``match`` with each test's holes added, or None where a test guards it nowhere."""
        at = root.descendant_for_byte_range(match.node.start, match.node.end)
        found = guard_values(at, source, self.tests, self.optional, self.gathered) if at is not None else None
        return None if found is None else Found(match.node, {**match.values, **found}, match.spans)

    def grouped(self, entries: list[Entry]) -> Json:
        """The entries' values, grouped where ``by`` is set."""
        if self.order:
            entries = [Entry(Found(one.found.node, {name: one.found.values[name] for name in self.order}, one.found.spans),
                             one.group) for one in entries]
        if self.one:
            if len(entries) != 1:
                raise FactNotFound(f"{len(entries)} matches, wanted one")
            return entries[0].found.values
        if self.by is None:
            return [one.found.values for one in entries]
        groups: dict[str, list[dict[str, Json]]] = {}
        for one in entries:
            groups.setdefault(str(one.group), []).append(one.found.values)
        return {key: [*rows] for key, rows in groups.items()}

    def _group(self, found: Found, root: Node, prototypes: dict[str, Node], source: bytes) -> str | None:
        if self.by is None:
            return None
        if isinstance(self.by, str):
            return str(found.values[self.by])
        at = root.descendant_for_byte_range(found.node.start, found.node.end)
        if at is None:
            return None
        if isinstance(self.by, Method):
            return place_of(prototypes, at, source)
        try:
            name = enclosing_behaviour(prototypes, at)
        except FactNotFound:
            return None
        return name.removeprefix(self.by.prefix) if name.startswith(self.by.prefix) else None


def guarded_by(node: Node, source: bytes) -> list[Node]:
    """Every test the code passes to reach ``node`` (:func:`core.extract.guards.guards`,
    those it passes as written, not negated), and the condition of each loop
    holding it, innermost first."""
    found = [one.node for one in guards(node, source) if not one.negated and one.node is not None]
    current = node.parent
    while current is not None and current.type not in BOUNDARIES:
        if current.type in {"for_statement", "while_statement"}:
            condition = current.child_by_field_name("condition")
            if condition is not None and condition.type == "expression_statement" and condition.named_children:
                condition = condition.named_children[0]
            if condition is not None:
                found.append(condition)
        current = current.parent
    return found


def _root(node: Node) -> Node:
    while node.parent is not None:
        node = node.parent
    return node


@dataclass(frozen=True, eq=False)
class Kinds:
    """Several collections' entries as one list in the code's order:
    ``{into: [{"kind": name, field: value, ...}]}``, each kind's fields in the
    order it names them. Compared and hashed as itself.

    Raises:
        FactNotFound: If no kind has an entry, or a collection refuses.
    """

    kinds: Mapping[str, tuple[Collect, tuple[str, ...]]]
    into: str

    def __call__(self, node: Node, source: bytes) -> Record:
        with in_bundle(node):
            found = [
                (one.found.node.start, {"kind": name, **{field: one.found.values[field] for field in fields}})
                for name, (collect, fields) in self.kinds.items()
                for one in collect.entries(node, source)
            ]
        if not found:
            raise FactNotFound(f"no entry of {', '.join(self.kinds)}")
        return {self.into: [row for _at, row in sorted(found, key=lambda pair: pair[0])]}
