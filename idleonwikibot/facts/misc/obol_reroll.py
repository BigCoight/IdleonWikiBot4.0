"""What rerolling an obol at the altar can change, and how likely each change is.

The altar's reroll makes ``rolls`` independent rolls on the obol's bonus stats,
each a chain the code walks in order::

    1 == randomInt(0, 10) && Type != CIRCLE_OBOL && Type != SQUARE_OBOL ? Weapon_Power = randomInt(-1, 1)
    : 1 == randomInt(0, 4) ? STR = randomInt(-1, 1 + ID)
    : 1 == randomInt(0, 3) ? AGI = ...
    : 1 == randomInt(0, 2) ? WIS = ...
    : 1 == randomInt(0, 2) ? LUK = ...
    : 1 == randomInt(1, 2) && UQ2txt != "0" ? UQ2val = randomInt(-1, 1)
    : UQ1txt != "0" && UQ1val = randomInt(-1, 1)

``randomInt`` takes both ends. ``ID`` is the obol's rarity from 0. A later roll
on the same stat replaces the earlier, and the bonus map is emptied first, so
a reroll keeps nothing of the last one. The record holds the steps in order,
each with its odds (``1 == randomInt(low, high)``), the obol types it skips,
the misc text it needs, and its range, its top as the code writes it.

The chain is read on the canonical tree of the loop holding the first step's
skipped type: the loop's ``if`` is the first step, its ``else`` the rest.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.anchors import Literal, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import HoleRefused, Spliced
from idleonwikibot.models.base import Model

#: The type the first step skips: its loop is the reroll.
SKIPPED = Literal("CIRCLE_OBOL")
#: A range's top as the code writes it, the obol's rarity as ``ID``.
TOP = Spliced(names=(("ItemDefinitionsGET.h[$_].h.ID", "ID"),))


def _parts(test: Canon) -> list[Canon]:
    """A test's value, each part of an ``&&`` on its own."""
    if test.kind == "seq" and test.children:
        test = test.children[-1]
    if test.kind == "binary" and test.label == "&&":
        return [part for one in test.children for part in _parts(one)]
    return [test]


def _number(node: Canon) -> int | None:
    if node.kind == "num" and isinstance(node.value, float) and node.value.is_integer():
        return int(node.value)
    if node.kind == "unary" and node.label == "-" and node.children:
        inner = _number(node.children[0])
        return None if inner is None else -inner
    return None


def _drawn(node: Canon) -> list[int] | None:
    """``[low, high]`` of ``random.randomInt(low, high)``, or None."""
    if node.kind != "method" or node.label != "randomInt" or len(node.children) < 2:
        return None
    ends = [_number(one) for one in node.children[-2:]]
    return None if None in ends else [int(one or 0) for one in ends]


def _step(test: Canon | None, arm: Canon, source: bytes) -> dict[str, Any]:
    """One step: its odds, the types it skips, the text it needs, and the stat it rolls."""
    odds, skips, needs = None, [], ""
    for part in _parts(test) if test is not None else []:
        sides = part.children if part.kind == "binary" and len(part.children) == 2 else ()
        if part.label == "==" and sides and any(_number(one) == 1 for one in sides):
            odds = next((found for one in sides if (found := _drawn(one)) is not None), odds)
        elif part.label == "!=" and sides:
            read, said = sides
            if said.kind == "str" and read.kind == "member" and read.label == "Type":
                skips.append(str(said.value))
            elif said.kind == "str" and said.value == "0" and read.kind == "member":
                needs = read.label
    for one in sorted(arm.walk(), key=lambda one: one.start):
        if one.kind == "assign" and len(one.children) == 2 and one.children[0].kind == "member":
            value = one.children[1]
            if value.kind == "method" and value.label == "randomInt" and len(value.children) >= 2:
                low = _number(value.children[-2])
                if low is None:
                    continue
                try:
                    high = TOP.read_from(value.children[-1], source)
                except HoleRefused as error:
                    raise FactNotFound(f"an obol reroll step's top: {error}") from error
                return {"stat": one.children[0].label, "odds": odds, "skips": skips, "needs": needs,
                        "low": low, "high": high}
    raise FactNotFound("an obol reroll step rolls no stat")


def _loops(root: Node, source: bytes) -> list[Node]:
    found = {}
    for one in occurrences(root, source, SKIPPED):
        loop = one.parent
        while loop is not None and loop.type != "for_statement":
            loop = loop.parent
        if loop is not None:
            found[(loop.start_byte, loop.end_byte)] = loop
    return list(found.values())


def read_obol_reroll(root: Node, source: bytes) -> Record:
    """``{"rolls", "steps": [{stat, odds, skips, needs, low, high}]}``, ``high`` the code's text.

    Raises:
        FactNotFound: If the chain is not found once, or a step cannot be read.
    """
    loops = _loops(root, source)
    if len(loops) != 1:
        raise FactNotFound(f"the obol reroll chain is written {len(loops)} times, not once")
    condition = loops[0].child_by_field_name("condition")
    test = condition.named_children[0] if condition is not None and condition.type == "expression_statement" else condition
    bound = test.child_by_field_name("left") if test is not None else None
    if bound is None or bound.type != "number":
        raise FactNotFound("the obol reroll loop has no number of rolls")
    body = canonical_of(loops[0])
    first = next((one for one in body.walk() if one.kind == "if" and len(one.children) == 3), None)
    if first is None:
        raise FactNotFound("the obol reroll loop holds no chain")
    steps = [_step(first.children[0], first.children[1], source)]
    node: Canon | None = first.children[2]
    while node is not None:
        if node.kind == "block" and len(node.children) == 1:
            node = node.children[0]
        elif node.kind == "ternary" and len(node.children) == 3:
            steps.append(_step(node.children[0], node.children[1], source))
            node = node.children[2]
        elif node.kind == "binary" and node.label == "&&" and len(node.children) == 2:
            steps.append(_step(node.children[0], node.children[1], source))
            node = None
        else:
            raise FactNotFound("the obol reroll chain ends in no misc step")
    if len(steps) < 6:
        raise FactNotFound(f"the obol reroll chain reads {len(steps)} steps")
    return {"rolls": int(literal(bound, source)), "steps": steps}


class Step(Model):
    """One of ``ObolRerollRecord.steps``."""

    stat: str
    odds: list[int] | None
    skips: list[str]
    needs: str
    low: int
    high: str


class ObolRerollRecord(Model):
    """The ``obol_reroll`` record."""

    rolls: int
    steps: list[Step]


OBOL_REROLL = Fact(
    name="obol_reroll",
    at=WHOLE_FILE,
    about="the stats an obol reroll can change, the odds of each and their range",
    read=read_obol_reroll,
    gives=ObolRerollRecord,
)
