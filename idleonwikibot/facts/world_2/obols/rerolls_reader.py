"""The reroll shape: a loop that rerolls stats, each step of its chain a test of
the odds and the types it skips, and the stat it rolls with its range.

The loop is the one holding ``skipped`` (the type its first step skips). Its
first step is an ``if``; the rest a chain of conditionals, the last an ``&&``.
A step's odds are the ``1 == randomInt(low, high)`` its test draws; ``!=``
tests of the item's ``Type`` are the types it skips, and a ``!= "0"`` test of
a member the text it needs. Its stat is the member it assigns a
``randomInt(low, top)``, ``top`` written by ``top``.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal
from idleonwikibot.core.extract.facts import FactNotFound, Record, exactly_one
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, and_parts
from idleonwikibot.facts.shapes.anchors import Literal, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import HoleRefused
from idleonwikibot.facts.shapes.written import Spliced


@dataclass(frozen=True, eq=False)
class Rerolls:
    """``{"rolls", "steps": [{stat, odds, skips, needs, low, high}]}``, ``high``
    the code's text. Compared and hashed as itself.

    Raises:
        FactNotFound: If the chain is not found once, or a step cannot be read.
    """

    skipped: Literal
    top: Spliced

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read(node, source, self.skipped, self.top)


def _number(node: Canon) -> int | None:
    if node.kind == "num" and isinstance(node.value, float) and node.value.is_integer():
        return int(node.value)
    if node.kind == "unary" and node.label == "-" and node.children:
        inner = _number(node.children[0])
        return None if inner is None else -inner
    return None


def _drawn(node: Canon) -> list[Json] | None:
    """``[low, high]`` of ``random.randomInt(low, high)``, or None."""
    if node.kind != "method" or node.label != "randomInt" or len(node.children) < 2:
        return None
    ends = [_number(one) for one in node.children[-2:]]
    return None if None in ends else [int(one or 0) for one in ends]


def _step(test: Canon | None, arm: Canon, source: bytes, top: Spliced) -> dict[str, Json]:
    """One step: its odds, the types it skips, the text it needs, and the stat it rolls."""
    odds: Json = None
    skips: list[Json] = []
    needs = ""
    for part in and_parts(test) if test is not None else []:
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
                    high = top.read_from(value.children[-1], source)
                except HoleRefused as error:
                    raise FactNotFound(f"a reroll step's top: {error}") from error
                return {"stat": one.children[0].label, "odds": odds, "skips": skips, "needs": needs,
                        "low": low, "high": high}
    raise FactNotFound("a reroll step rolls no stat")


def _loops(root: Node, source: bytes, skipped: Literal) -> list[Node]:
    found = {}
    for one in occurrences(root, source, skipped):
        loop = one.parent
        while loop is not None and loop.type != "for_statement":
            loop = loop.parent
        if loop is not None:
            found[(loop.start_byte, loop.end_byte)] = loop
    return list(found.values())


def _read(root: Node, source: bytes, skipped: Literal, top: Spliced) -> Record:
    loops = _loops(root, source, skipped)
    exactly_one(loops, "the reroll chain")
    condition = loops[0].child_by_field_name("condition")
    test = condition.named_children[0] if condition is not None and condition.type == "expression_statement" else condition
    bound = test.child_by_field_name("left") if test is not None else None
    if bound is None or bound.type != "number":
        raise FactNotFound("the reroll loop has no number of rolls")
    body = canonical_of(loops[0])
    first = next((one for one in body.walk() if one.kind == "if" and len(one.children) == 3), None)
    if first is None:
        raise FactNotFound("the reroll loop holds no chain")
    steps: list[Json] = [_step(first.children[0], first.children[1], source, top)]
    node: Canon | None = first.children[2]
    while node is not None:
        if node.kind == "block" and len(node.children) == 1:
            node = node.children[0]
        elif node.kind == "ternary" and len(node.children) == 3:
            steps.append(_step(node.children[0], node.children[1], source, top))
            node = node.children[2]
        elif node.kind == "binary" and node.label == "&&" and len(node.children) == 2:
            steps.append(_step(node.children[0], node.children[1], source, top))
            node = None
        else:
            raise FactNotFound("the reroll chain ends in no misc step")
    return {"rolls": int(literal(bound, source)), "steps": steps}
