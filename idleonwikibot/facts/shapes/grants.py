"""Holes that read what a run of code grants before it names its reward.

A screen that hands out a reward runs the grant and then names the reward
(``givReward("Gfoodcoupon", 1, "arcade"), this._TRIGGEREDtext = "a15"``), so a
reward's grant is the code before the naming in its own run (:class:`Preceding`),
read by :class:`Granted` as each kind of grant a pattern finds there.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, make, text
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType, Int, Number, Text
from idleonwikibot.facts.shapes.inside import Around, read_hole
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.facts.shapes.values import dug, entries, number

#: Kinds of syntax a run of code is: a comma sequence, or a block's statements.
RUNS = ("sequence_expression", "statement_block")


@dataclass(frozen=True, slots=True)
class Preceding(Around):
    """The code run before this code in its own sequence or block, as one run,
    read by ``hole``; nothing before it reads as an empty run. With ``direct``,
    only a run the code is itself an item of: code that is an arm of a
    conditional or the right of a test reads as an empty run."""

    hole: HoleType
    direct: bool = False

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        at = root.descendant_for_byte_range(node.start, node.end)
        through = ("parenthesized_expression", "assignment_expression") if self.direct else None
        while at is not None and at.parent is not None and at.parent.type not in RUNS:
            if through is not None and at.parent.type not in through:
                at = None
                break
            at = at.parent
        if at is None and self.direct:
            return read_hole(self.hole, make("seq", ",", (), node.start, node.start), source, root)
        if at is None or at.parent is None:
            raise HoleRefused(f"`{text(node)[:60]}` is in no run of code")
        before = [canonical_of(one) for one in at.parent.named_children if one.end_byte <= at.start_byte]
        start = before[0].start if before else node.start
        return read_hole(self.hole, make("seq", ",", tuple(before), start, start), source, root)

    def describe(self) -> str:
        return f"the code before, read as {self.hole.describe()}"


@dataclass(frozen=True, slots=True)
class Granted:
    """What a run of code grants, each kind present only where the run holds it:
    ``items`` given by ``give(item, qty, ...)`` -- each picked ``below`` the
    run's own draw (``below > x.draw ? give(...)``) or at a fresh draw's
    ``chance`` -- the account ``slots`` it sets, ``gems``, ``money``, the
    ``currencies`` it touches, the picture it ``placed`` last and the ``portal``
    it opens last (``x._TRIGGEREDtext = "d1"``). An empty run grants nothing."""

    give: str
    draw: str
    portal: str = "d"

    def read(self, node: Canon) -> dict[str, Json]:
        # A run's own sequence is not one more match of its last value.
        nodes = sorted((one for part in (node.children if node.kind == "seq" else (node,)) for one in part.walk()),
                       key=lambda one: one.start)
        found: dict[str, Json] = {}
        picks = self._picks(nodes)
        items: list[Json] = [{"item": dug(read, str, "item"), "qty": number(read, "qty"), **picks.get(dug(read, str, "item"), {})}
                             for read in self._all(nodes, f"{self.give}($item, $qty, $$$)", {"item": Text(), "qty": Int()})]
        if items:
            found["items"] = items
        slots = sorted({number(read, "slot") for read in self._all(nodes, "OptionsListAccount[$slot] = $_", {"slot": Int()})})
        if slots:
            found["slots"] = [*slots]
        if any(one.label == "GemsOwned" or one.value == "GemsOwned" for one in nodes):
            found["gems"] = True
        if any(one.kind == "assign" and one.children and one.children[0].kind in ("member", "attr")
               and one.children[0].label == "Money" for one in nodes):
            found["money"] = True
        currencies = sorted({one.label for one in nodes if one.kind == "member" and one.children
                             and text(one.children[0]) == "CurrenciesOwned.h"})
        if currencies:
            found["currencies"] = [*currencies]
        placed = [dug(read, str, "picture") for read in self._all(nodes, "addImgInst($picture)", {"picture": Text(suffix=".png")})]
        if placed:
            found["placed"] = placed[-1]
        portal = [name for read in self._all(nodes, "$_._TRIGGEREDtext = $portal", {"portal": Text()})
                  if (name := dug(read, str, "portal"))[:1] == self.portal and name[1:].isdigit()]
        if portal:
            found["portal"] = portal[-1]
        return found

    @staticmethod
    def _all(nodes: list[Canon], wanted: str, holes: Mapping[str, HoleType]) -> list[dict[str, Json]]:
        return [found for one in nodes if (found := read_on(wanted, one, holes)) is not None]

    def _picks(self, nodes: list[Canon]) -> dict[str, dict[str, float]]:
        """Each item a draw picks, by name: ``below`` the run's draw or at a fresh draw's ``chance``."""
        picks: dict[str, dict[str, float]] = {}
        for one in nodes:
            if one.kind != "ternary" or len(one.children) != 3:  # noqa: PLR2004 -- a test and two branches
                continue
            arm = one.children[1].children[0] if one.children[1].kind == "seq" and one.children[1].children else one.children[1]
            item = read_on(f"{self.give}($item, $_, $$$)", arm, {"item": Text()})
            if item is None:
                continue
            for name, wanted in (("below", f"$at > $_.{self.draw}"), ("chance", "$at > random.randomFloat()")):
                drawn = read_on(wanted, one.children[0], {"at": Number()})
                if drawn is not None:
                    picks.setdefault(dug(item, str, "item"), {})[name] = number(drawn, "at")
                    break
        return picks

    def describe(self) -> str:
        return "what the code grants"


@dataclass(frozen=True, slots=True)
class Last(Around):
    """The last value of the list ``hole`` reads, as ``{key: value}``; None where it is empty."""

    hole: HoleType
    key: str

    def read_in(self, node: Canon, source: bytes, root: Node) -> dict[str, Json] | None:
        values = read_hole(self.hole, node, source, root)
        return {self.key: entries(values)[-1]} if values else None

    def describe(self) -> str:
        return f"the last {self.hole.describe()}"


@dataclass(frozen=True, slots=True)
class ArmLimit(Around):
    """The limit of the conditional whose arm runs this code: the number
    ``test`` reads in its condition (its ``limit``) where the code is in its
    consequence, 1 where it is its last alternative, None where it is neither."""

    test: str

    def read_in(self, node: Canon, source: bytes, root: Node) -> float | None:
        child = root.descendant_for_byte_range(node.start, node.end)
        while child is not None and child.parent is not None and child.parent.type not in RUNS:
            child = child.parent
        at = child.parent if child is not None else None
        while at is not None and at.type in ("sequence_expression", "parenthesized_expression"):
            child, at = at, at.parent
            if at is not None and at.type == "ternary_expression":
                if at.child_by_field_name("consequence") == child:
                    found = read_on(self.test, canonical_of(at.child_by_field_name("condition") or at), {"limit": Number()})
                    return number(found, "limit") if found else None
                return 1.0 if at.child_by_field_name("alternative") == child else None
        return None

    def describe(self) -> str:
        return "the limit of the arm it runs in"
