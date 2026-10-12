"""The anvil recipe each purchase of a merit shop row unlocks.

``_customEvent_TaskShopPurchase`` tests the shop (``N == this._GenINFO[2]``), the
row (``R == this._TriggerNUM``) and the row's level before the purchase
(``L == Tasks[2][shop][row]``), and unlocks one recipe:
``AnvilCraftStatus[tab][recipe] = 0`` (tab and recipe counted from 0, as
``ItemToCraftNAME`` holds them). The first purchase is level 0.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    literal,
    strings_equal_to,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: What a purchase sets: a recipe's state, 0 being unlocked.
STATUS = "AnvilCraftStatus"

SHOP = re.compile(r"^(\d+)\s*==\s*this\._GenINFO\[2\]$")
ROW = re.compile(r"^(\d+)\s*==\s*this\._TriggerNUM$")
LEVEL = re.compile(r'^(\d+)\s*==\s*a\.engine\.getGameAttribute\("Tasks"\)\[2\]')


def read_merit_recipe_unlocks(root: Node, source: bytes) -> Record:
    """Each unlock: the shop, the row, the level before the purchase, and the recipe's tab and place.

    Raises:
        FactNotFound: If no purchase unlocks a recipe, or one sits under no shop, row and level test.
    """
    unlocks: list[dict[str, int]] = []
    for string in sorted(strings_equal_to(root, STATUS), key=lambda node: node.start_byte):
        found = _unlock(string, source)
        if found is None:
            continue
        tab, recipe, node = found
        tests = _tests(node, source)
        shop = next((int(m.group(1)) for t in tests if (m := SHOP.match(t))), None)
        row = next((int(m.group(1)) for t in tests if (m := ROW.match(t))), None)
        level = next((int(m.group(1)) for t in tests if (m := LEVEL.match(t))), None)
        if shop is None or row is None or level is None:
            continue
        unlocks.append({"shop": shop, "row": row, "level": level, "tab": tab, "recipe": recipe})
    if not unlocks:
        raise FactNotFound(f"no merit purchase sets {STATUS}")
    return {"unlocks": unlocks}


def _unlock(string: Node, source: bytes) -> tuple[int, int, Node] | None:
    """``AnvilCraftStatus[tab][recipe] = 0`` around the attribute's name, as numbers."""
    node = string
    while node.parent is not None and node.type != "assignment_expression":
        node = node.parent
        if node.type not in ("arguments", "call_expression", "subscript_expression", "assignment_expression",
                             "member_expression"):
            return None
    if node.type != "assignment_expression":
        return None
    found = re.fullmatch(r'a\.engine\.getGameAttribute\("AnvilCraftStatus"\)\[(\d+)\]\[(\d+)\]',
                         text_of(_field(node, "left"), source))
    right = unwrapped(_field(node, "right"))
    if found is None or right.type != "number" or literal(right, source) != 0:
        return None
    return int(found.group(1)), int(found.group(2)), node


def _tests(node: Node, source: bytes) -> list[str]:
    """The tests that guard a node: if conditions, the left of an ``&&``, a conditional's condition."""
    out: list[str] = []
    child, parent = node, node.parent
    while parent is not None:
        # An if's condition guards its own branch only, never its else.
        if parent.type == "if_statement" and parent.child_by_field_name("consequence") == child:
            out += _conjoined(unwrapped(_field(parent, "condition")), source)
        elif (parent.type == "binary_expression" and text_of(_field(parent, "operator"), source) == "&&"
              and parent.child_by_field_name("right") == child):
            out += _conjoined(unwrapped(_field(parent, "left")), source)
        elif parent.type == "ternary_expression" and parent.child_by_field_name("consequence") == child:
            out += _conjoined(unwrapped(_field(parent, "condition")), source)
        child, parent = parent, parent.parent
    return out


def _conjoined(node: Node, source: bytes) -> list[str]:
    """The tests an ``&&`` chain joins, each on its own (one test where there is no ``&&``)."""
    if node.type == "binary_expression" and text_of(_field(node, "operator"), source) == "&&":
        return _conjoined(unwrapped(_field(node, "left")), source) + _conjoined(unwrapped(_field(node, "right")), source)
    return [text_of(node, source)]


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class MeritRecipeUnlocksRecord(Model):
    """The ``merit_recipe_unlocks`` record: each unlock in the code's order."""

    unlocks: list[dict[str, int]]


#: The anvil recipe each merit purchase unlocks.
MERIT_RECIPE_UNLOCKS = Fact(
    name="merit_recipe_unlocks",
    at=WHOLE_FILE,
    about="the anvil recipe each purchase of a merit shop row unlocks",
    read=read_merit_recipe_unlocks,
    gives=MeritRecipeUnlocksRecord,
)
