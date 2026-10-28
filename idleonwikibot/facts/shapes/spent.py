"""The spent shape: a counter one function adds to, and what its behaviour
spends it on; and where a block is called.

A clause that hands time elsewhere names a key (``AFKcode("Pets", 3)``); the
keyed function's branch for that key adds to one behaviour's scratch counter
(``ActorEvents_548._GenINFO[35]``), and that behaviour spends the counter:
**each assignment whose value reads it is a place the time advances**.
:class:`Spent` reads the clauses, then follows each key to its spends.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototypes,
    function_body,
    place_of,
)
from idleonwikibot.core.extract.facts import FactNotFound, Reader, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.holes import HoleType, Int, Text
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.facts.shapes.values import dug, entries, table, whole

#: A branch's test of its key, and the counter it adds to.
TEST: tuple[str, dict[str, HoleType]] = ("$_ == $key", {"key": Text()})
COUNTER: tuple[str, dict[str, HoleType]] = (
    "PixelHelperActor[$_].behaviors.getBehavior($behaviour)._GenINFO[$slot] = $_",
    {"behaviour": Text(), "slot": Int()},
)


@dataclass(frozen=True, eq=False)
class Spent:
    """``read``'s record, and ``spends``: for each ``key`` its ``rows`` name,
    the targets the counter ``_customBlock_<via>``'s branch for it adds to is
    spent on, in the code's order. Compared and hashed as itself.

    Raises:
        FactNotFound: If a key has no branch, its branch no counter, or the
            counter's behaviour never spends it.
    """

    read: Reader
    rows: str
    key: str
    via: str

    def __call__(self, node: Node, source: bytes) -> Record:
        record = self.read(node, source)
        prototypes = behaviour_prototypes(node, source)
        spends: dict[str, Json] = {}
        for key in sorted({dug(table(one), str, self.key) for one in entries(record, self.rows)}):
            behaviour, slot = self._counter(node, source, key)
            prototype = prototypes.get(f"scripts.{behaviour}")
            if prototype is None:
                raise FactNotFound(f"{behaviour} has no prototype")
            found = _spends(prototype, slot)
            spends[key] = [*found]
            if not found:
                raise FactNotFound(f"{behaviour} never spends _GenINFO[{slot}]")
        return {**table(record), "spends": spends}

    def _counter(self, node: Node, source: bytes, key: str) -> tuple[str, int]:
        """The behaviour and ``_GenINFO`` slot ``via``'s branch for ``key`` adds to."""
        for one in canonical_of(function_body(node, source, self.via)).walk():
            if one.kind != "ternary" or len(one.children) < 2:  # noqa: PLR2004 -- a test and a branch
                continue
            test = read_on(TEST[0], one.children[0], TEST[1])
            if test is None or test["key"] != key:
                continue
            counter = read_on(COUNTER[0], one.children[1], COUNTER[1])
            if counter is None:
                raise FactNotFound(f"{self.via}'s {key!r} branch adds to no behaviour's counter")
            return str(counter["behaviour"]), whole(counter["slot"])
        raise FactNotFound(f"{self.via} has no {key!r} branch")


def _reads(node: Canon, wanted: str) -> bool:
    return any(text(one) == wanted for one in node.walk())


def _spends(prototype: Node, slot: int) -> list[str]:
    """Each target the behaviour adds its counter to, as the code writes it, in the code's order."""
    counter = f"this._GenINFO[{slot}]"
    found: list[str] = []
    for node in sorted(canonical_of(prototype).walk(), key=lambda one: one.start):
        if node.kind != "assign" or len(node.children) != 2:  # noqa: PLR2004 -- a target and a value
            continue
        target = text(node.children[0])
        if target != counter and _reads(node.children[1], counter) and target not in found:
            found.append(target)
    return found


@dataclass(frozen=True, eq=False)
class Callers:
    """``{into: [place, ...]}``: each ``<behaviour>.<method>`` or block calling
    ``_customBlock_<block>``, sorted; its definition is not a call. Compared
    and hashed as itself."""

    block: str
    into: str = "callers"

    def __call__(self, node: Node, source: bytes) -> Record:
        prototypes = behaviour_prototypes(node, source)
        call = f"_customBlock_{self.block}(".encode()
        found: set[str] = set()
        at = source.find(call)
        while at != -1:
            name = node.descendant_for_byte_range(at, at + len(call) - 1)
            member = name.parent if name is not None else None
            if member is not None and member.type == "member_expression" and member.parent is not None \
                    and member.parent.type == "call_expression":
                found.add(place_of(prototypes, member, source))
            at = source.find(call, at + 1)
        return {self.into: [*sorted(found)]}
