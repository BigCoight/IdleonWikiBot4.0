"""Tests read as atoms: each kind of test a pattern with holes.

A screen that decides by tests (a picker choosing its next case) is read test
by test, as **atoms**: a test is the first kind whose pattern matches it and
whose holes read, as that kind's fields and holes; an ``&&`` of tests is
``{"all": [...]}``; a test met negated (an ``else``, the left of an ``||``) is
``{"not": [atom]}``, or, where the atom says whether something is held, the
same atom with the flag flipped; a test of no kind is ``{"code": <its code>}``.

:class:`Guards` reads every test the code passes to reach a match;
:class:`Alternatives` reads a condition of ``||``-joined parts, each the atoms
of its ``&&``-joined tests; :class:`Enclosing` reads the tests around code
through the functions holding it.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.guards import guards
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.holes import Code, HoleRefused, HoleType
from idleonwikibot.facts.shapes.inside import Around, read_hole
from idleonwikibot.facts.shapes.pattern import matches, pattern

#: The flag an atom says something is held by, flipped where the test is negated.
HELD = "held"


@dataclass(frozen=True, slots=True)
class Atom:
    """One kind of test: its pattern and the holes it reads, ``fields`` laid in
    front of them (``{"op": "<"}``), the test's own code under ``whole`` where
    given, or the atom ``made`` makes of these."""

    pattern: str
    holes: Mapping[str, HoleType]
    fields: Mapping[str, Json] = field(default_factory=dict)
    made: Callable[[dict[str, Json]], dict[str, Json]] | None = None
    whole: str | None = None


def negated(atom: dict[str, Json]) -> dict[str, Json]:
    """``atom`` met negated: its held flag flipped, or ``{"not": [atom]}``."""
    held = atom.get(HELD)
    if isinstance(held, bool) and "not" not in atom and "code" not in atom:
        return {**atom, HELD: not held}
    return {"not": [atom]}


@dataclass(frozen=True, slots=True)
class Atoms(Around):
    """A test read as an atom of the first of ``kinds`` that reads it; an ``&&``
    of tests as ``{"all": [...]}``; any other test as ``{"code": ...}``, read by
    ``otherwise``."""

    kinds: tuple[Atom, ...]
    otherwise: HoleType = field(default_factory=Code)

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Json]:
        if node.kind == "binary" and node.label == "&&":
            return {"all": [self.read_in(part, source, root) for part in node.children]}
        for kind in self.kinds:
            for binding in matches(pattern(kind.pattern), node):
                try:
                    values = {name: read_hole(hole, binding[name], source, root) for name, hole in kind.holes.items()}
                except HoleRefused:
                    continue
                atom = {**kind.fields, **values, **({kind.whole: text(node)} if kind.whole is not None else {})}
                return kind.made(atom) if kind.made is not None else atom
        return {"code": read_hole(self.otherwise, node, source, root)}

    def describe(self) -> str:
        return "a test of " + str(len(self.kinds)) + " kinds"


@dataclass(frozen=True, slots=True)
class Guards(Around):
    """Every test the code passes to reach this code, outermost first, each read
    by ``atoms`` (a negated one negated); with ``until``, only the tests up to
    the first one matching that pattern, it included: the tests of one branch
    of a function, not the function's own."""

    atoms: Atoms
    until: str | None = None

    def read_in(self, node: Canon, source: bytes, root: Node) -> list[Json]:
        # Imported here: the anchors read holes, which read this module's neighbours.
        from idleonwikibot.facts.shapes.anchors import canonical_of

        at = root.descendant_for_byte_range(node.start, node.end)
        if at is None:
            raise HoleRefused("the code is in no node of the bundle")
        read: list[Json] = []
        last = pattern(self.until) if self.until is not None else None
        for guard in guards(at, source):
            if guard.node is None:
                read.append({"code": " ".join(guard.text.split())})
                continue
            test = canonical_of(guard.node)
            atom = self.atoms.read_in(test, source, root)
            read.append(negated(atom) if guard.negated else atom)
            if last is not None and matches(last, test):
                break
        return read[::-1]

    def describe(self) -> str:
        return "the tests guarding it, as atoms"


@dataclass(frozen=True, slots=True)
class Alternatives(Around):
    """A condition of ``||``-joined parts, each read as the atoms of its
    ``&&``-joined tests: ``[[atom, ...], ...]``."""

    atoms: Atoms

    def read_in(self, node: Canon, source: bytes, root: Node) -> list[Json]:
        parts = node.children if node.kind == "binary" and node.label == "||" else (node,)
        return [[self.atoms.read_in(test, source, root) for test in _conjoined(part)] for part in parts]

    def describe(self) -> str:
        return "each alternative's tests, as atoms"


def _conjoined(node: Canon) -> tuple[Canon, ...]:
    return node.children if node.kind == "binary" and node.label == "&&" else (node,)


def _enclosing(node: Node) -> list[Node]:
    """The tests guarding ``node``, nearest first, through every function holding
    it: the test of each ``if`` or conditional whose consequence holds it (the
    last of a sequence the minifier folded into it), the left of each ``&&``
    whose right holds it."""
    # Imported here: the guards module reads the syntax this module only names.
    from idleonwikibot.core.extract.guards import valued

    found: list[Node] = []
    current = node
    while current.parent is not None:
        parent = current.parent
        condition = parent.child_by_field_name("condition") if parent.type in {"if_statement", "ternary_expression"} else None
        if condition is not None and parent.child_by_field_name("consequence") == current:
            test = valued(condition)
            while test.type == "sequence_expression" and test.named_children:
                test = valued(test.named_children[-1])
            found.append(test)
        operator = parent.child_by_field_name("operator") if parent.type == "binary_expression" else None
        left = parent.child_by_field_name("left")
        if operator is not None and operator.type == "&&" and left is not None and parent.child_by_field_name("right") == current:
            found.append(left)
        current = parent
    return found


@dataclass(frozen=True, slots=True)
class Enclosing(Around):
    """What ``tests`` read in the tests guarding this code through every function
    holding it (a callback is guarded by the tests around the call handing it
    on), nearest first: each hole as the list of its values, every match in a
    test counted."""

    tests: tuple[tuple[str, Mapping[str, HoleType]], ...]

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Json]:
        # Imported here: the anchors read holes, which read this module's neighbours.
        from idleonwikibot.facts.shapes.anchors import canonical_of

        at = root.descendant_for_byte_range(node.start, node.end)
        found: dict[str, list[Json]] = {name: [] for _test, holes in self.tests for name in holes}
        for test in _enclosing(at) if at is not None else []:
            tree = canonical_of(test)
            for wanted, holes in self.tests:
                for one in sorted(tree.walk(), key=lambda one: one.start):
                    for binding in matches(pattern(wanted), one):
                        try:
                            read = {name: read_hole(hole, binding[name], source, root) for name, hole in holes.items()}
                        except HoleRefused:
                            continue
                        for name, value in read.items():
                            found[name].append(value)
        return {name: [*values] for name, values in found.items()}

    def describe(self) -> str:
        return "the tests around it, through the functions holding it"
