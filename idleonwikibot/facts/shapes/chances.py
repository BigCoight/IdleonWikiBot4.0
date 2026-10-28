"""Holes that read the chance code is reached, and what is run beside it.

A roll pushes a drop under tests joined by ``&&`` and conditionals on draws::

    .12 > random.randomFloat() && (1 == random.randomInt(1, 2) ? L.push("Pearl4") : L.push("Pearl5"), L2.push(1))

:class:`Reached` reads the chance of reaching the code from those tests, and
the marks the others set (the world a test of the map starts it in);
:class:`Beside` reads code run beside it in its parenthesised run, and
:class:`Next` the code a test runs once it passes.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, and_parts, text
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType, Int, Number
from idleonwikibot.facts.shapes.inside import Around
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.facts.shapes.values import number

#: A draw against a chance: ``p > random.randomFloat()``, taken at ``p``.
DRAW = ("$p > random.randomFloat()", {"p": Number()})
#: A draw of one in ``n``: ``random.randomInt(1, n) == 1``, taken at ``1 / n``.
ONE_IN = ("random.randomInt(1, $n) == 1", {"n": Int()})
#: Where a climb from the code stops: the statement or loop it runs in.
STOPS = ("statement_block", "for_statement")


@dataclass(frozen=True, slots=True)
class Reached(Around):
    """``{"chance": ..., **marks}``: the chance the code is reached through the
    tests on its left in ``&&`` chains and the conditionals it is an arm of,
    up to the statement it runs in. A test on a draw multiplies the chance by
    its own (the other arm of a conditional by what is left); a one-in-``n``
    draw by ``1 / n`` in either arm; a test of ``marks`` -- ``(pattern, hole
    name)`` -- sets that mark, ``defaults`` giving each mark where no test sets
    it. A test of another kind refuses."""

    marks: tuple[tuple[str, Mapping[str, HoleType]], ...] = ()
    defaults: Mapping[str, Json] = field(default_factory=dict)

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Json]:
        at = root.descendant_for_byte_range(node.start, node.end)
        found: dict[str, Json] = {"chance": 1.0, **self.defaults}
        while at is not None and at.parent is not None and at.parent.type not in STOPS:
            parent = at.parent
            if parent.type == "binary_expression" and nodes.operator(parent) == "&&":
                if parent.child_by_field_name("right") == at:
                    for test in and_parts(canonical_of(nodes.field(parent, "left"))):
                        self._gate(test, found)
            elif parent.type == "ternary_expression" and parent.child_by_field_name("condition") != at:
                self._arm(canonical_of(nodes.field(parent, "condition")), parent.child_by_field_name("consequence") == at,
                          found)
            at = parent
        return found

    def _gate(self, test: Canon, found: dict[str, Json]) -> None:
        drawn = read_on(DRAW[0], test, DRAW[1])
        if drawn is not None:
            found["chance"] = number(found, "chance") * number(drawn, "p")
            return
        for wanted, holes in self.marks:
            marked = read_on(wanted, test, holes)
            if marked is not None:
                found.update(marked)
                return
        raise HoleRefused(f"a test of another kind: `{text(test)[:60]}`")

    @staticmethod
    def _arm(test: Canon, taken: bool, found: dict[str, Json]) -> None:
        drawn = read_on(DRAW[0], test, DRAW[1])
        if drawn is not None:
            found["chance"] = number(found, "chance") * (number(drawn, "p") if taken else 1 - number(drawn, "p"))
            return
        one_in = read_on(ONE_IN[0], test, ONE_IN[1])
        if one_in is None:
            raise HoleRefused(f"an arm of a test of another kind: `{text(test)[:60]}`")
        found["chance"] = number(found, "chance") * (1 / number(one_in, "n"))

    def describe(self) -> str:
        return "the chance the code is reached"


@dataclass(frozen=True, slots=True)
class Beside(Around):
    """The holes of the first match of ``pattern`` in the parenthesised run the
    code sits in; each None where it holds none."""

    pattern: str
    holes: Mapping[str, HoleType]

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Json]:
        at = root.descendant_for_byte_range(node.start, node.end)
        while at is not None and at.parent is not None and at.parent.type not in ("parenthesized_expression", "program"):
            at = at.parent
        tree = canonical_of(at) if at is not None else None
        found = next((found for one in sorted(tree.walk(), key=lambda one: one.start)
                      if (found := read_on(self.pattern, one, self.holes)) is not None), None) if tree else None
        return found if found is not None else dict.fromkeys(self.holes)

    def describe(self) -> str:
        return f"the {self.pattern} beside it"


@dataclass(frozen=True, slots=True)
class Next(Around):
    """The part of the ``&&`` chain this code is a test in that runs once it
    passes (``a && test && next && ...``), read by ``hole``; ``absent`` where the
    code is no test of a chain, or its last part."""

    hole: HoleType
    absent: Json = None

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        # Imported here: the hole reader reads the shapes this module's neighbours declare.
        from idleonwikibot.facts.shapes.inside import read_hole
        from idleonwikibot.facts.shapes.payouts import syntax_of

        current = syntax_of(node, root)
        while current.parent is not None:
            parent = current.parent
            if parent.type == "parenthesized_expression":
                current = parent
                continue
            operator = parent.child_by_field_name("operator")
            if parent.type != "binary_expression" or operator is None or operator.type != "&&":
                break
            right = parent.child_by_field_name("right")
            if parent.child_by_field_name("left") == current and right is not None:
                return read_hole(self.hole, canonical_of(right), source, root)
            current = parent
        return self.absent

    def describe(self) -> str:
        return f"what the test runs, read as {self.hole.describe()}"

