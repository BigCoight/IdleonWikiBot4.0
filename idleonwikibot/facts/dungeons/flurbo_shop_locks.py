"""What the Flurbo shop says of an item that needs the one before it: the line it draws in place of the price.

The shop screen draws, for the selected item (``this._GenINFO[84]``, its row of
``DungFlurboShop``) that it will not sell yet, one line from a threshold chain
on the item's row::

    4 > this._GenINFO[84] ? this._DT = "Honestly_I_havent..." :
    9 > this._GenINFO[84] ? this._DT = "You_must_get_(and_use)_the_previous_Star_Talent_to_Max_Lv_"
        + Math.round(60 + 10 * (c.asNumber(this._GenINFO[84]) - 4)) + "+_before_you_can_purchase_this!" :
    14 > this._GenINFO[84] ? this._DT = "You_must_purchase_the_previous_Pendant..." :
    this._DT = "You_must_purchase_the_previous_Ring..."

An arm is the rows below its threshold (the last arm, every row after) and its
line; a line with a level in it is read as the words before it, the level
``base + step × (row - from)``, and the words after it.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.holes import HoleRefused, Int
from idleonwikibot.facts.shapes.pattern import matches, pattern
from idleonwikibot.models.base import Model

#: A line of the chain: the chain is the one holding it.
PENDANT = "You_must_purchase_the_previous_Pendant_before_you_can_buy_this_one."

#: The selected row, and the text the chain sets.
ROW, TEXT = "this._GenINFO[84]", "this._DT"

#: A level that grows with the row: ``base + step * (row - from)``.
LEVEL = "$base + (this._GenINFO[84] - $from) * $step"


def read_flurbo_shop_locks(root: Node, source: bytes) -> Record:
    """Each arm's threshold (None for the last) and line.

    Raises:
        FactNotFound: If the chain is not found once, or an arm is not a test of
            the row and a line.
    """
    found = strings_equal_to(root, PENDANT)
    if len(found) != 1:
        raise FactNotFound(f"{PENDANT!r} is in {len(found)} places, not one")
    chain = found[0]
    while chain.parent is not None and not _tests_row(chain, source):
        chain = chain.parent
    # Up through the arms before it: each a test of the row whose alternative holds this one.
    while True:
        above = chain.parent
        while above is not None and above.type == "parenthesized_expression":
            above = above.parent
        if above is None or not _tests_row(above, source):
            break
        chain = above
    if not _tests_row(chain, source):
        raise FactNotFound(f"{PENDANT!r} is in no chain on the row")
    arms: list[dict[str, object]] = []
    node = chain
    while node.type == "ternary_expression":
        arms.append({"below": _threshold(_field(node, "condition"), source)} | _line(_field(node, "consequence"), source))
        node = unwrapped(_field(node, "alternative"))
    arms.append({"below": None} | _line(node, source))
    return {"arms": arms}


def _tests_row(node: Node, source: bytes) -> bool:
    """Whether a node is an arm of the chain: a conditional testing the row against a threshold."""
    if node.type != "ternary_expression":
        return False
    condition = unwrapped(_field(node, "condition"))
    return (condition.type == "binary_expression" and text_of(_field(condition, "operator"), source) == ">"
            and ROW in text_of(_field(condition, "right"), source))


def _threshold(condition: Node, source: bytes) -> int:
    condition = unwrapped(condition)
    if (condition.type == "binary_expression" and text_of(_field(condition, "operator"), source) == ">"
            and ROW in text_of(_field(condition, "right"), source)):
        return int(literal(_field(condition, "left"), source))
    raise FactNotFound(f"an arm does not test the row: `{text_of(condition, source)[:80]}`")


def _line(consequence: Node, source: bytes) -> dict[str, object]:
    consequence = unwrapped(consequence)
    if consequence.type != "assignment_expression" or text_of(_field(consequence, "left"), source) != TEXT:
        raise FactNotFound(f"an arm sets no line: `{text_of(consequence, source)[:80]}`")
    parts = _joined(_field(consequence, "right"), source)
    texts = [part for part in parts if part.type == "string"]
    rounds = [part for part in parts if part.type == "call_expression"]
    if len(parts) == 1 and texts:
        return {"text": str(literal(texts[0], source)), "level": None, "after": None}
    if len(parts) == 3 and parts[0].type == "string" and parts[2].type == "string" and len(rounds) == 1:
        arguments = _field(rounds[0], "arguments").named_children
        found = matches(pattern(LEVEL), canonical_of(arguments[0])) if len(arguments) == 1 else []
        holes = {"base": Int(0, 99999), "from": Int(0, 999), "step": Int(0, 99999)}
        read = next((values for one in found if (values := _holes(one, holes)) is not None), None)
        if read is not None:
            base, step, start = read["base"], read["step"], read["from"]
            return {"text": str(literal(parts[0], source)), "level": {"base": base, "step": step, "from": start},
                    "after": str(literal(parts[2], source))}
    raise FactNotFound(f"a line is neither words nor words with a level: `{text_of(consequence, source)[:120]}`")


def _holes(binding: dict[str, Any], holes: dict[str, Int]) -> dict[str, int] | None:
    try:
        return {name: holes[name].read(code) for name, code in binding.items()}
    except HoleRefused:
        return None


def _joined(node: Node, source: bytes) -> list[Node]:
    """The pieces a ``+`` chain joins, in order."""
    node = unwrapped(node)
    if node.type == "binary_expression" and text_of(_field(node, "operator"), source) == "+":
        return _joined(_field(node, "left"), source) + _joined(_field(node, "right"), source)
    return [node]


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class FlurboShopLocksRecord(Model):
    """The ``flurbo_shop_locks`` record: the chain's arms in order, the last with no threshold."""

    arms: list[dict[str, object]]


#: The Flurbo shop's line for an item it will not sell yet.
FLURBO_SHOP_LOCKS = Fact(
    name="flurbo_shop_locks",
    at=WHOLE_FILE,
    about="the Flurbo shop's line for an item that needs the one before it",
    read=read_flurbo_shop_locks,
    gives=FlurboShopLocksRecord,
)
