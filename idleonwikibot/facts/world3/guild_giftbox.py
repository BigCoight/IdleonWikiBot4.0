"""What a Guild Giftbox rolls, read from the code that opens it.

The inventory's handler (``scripts.ActorEvents_38``) opens the box in place,
in the branch that tests the box's item::

    if ("Quest38" == "" + h.string(InventoryOrder[slot])) {
        DummyNumber = randomFloatBetween(0, 250);
        .5 > DummyNumber ? (DummyText2 = "Trophy9", DummyNumber = 1) : 45.5 > DummyNumber ? ...

one draw, its ranges each naming an item and how many. The roll reader
(:mod:`core.extract.rolls`) reads the branch, as it reads a card pack's pass.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    matches,
    strings_equal_to,
    text_of,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rolls.reader import RollReader
from idleonwikibot.core.extract.rolls.tested import tested_statements
from idleonwikibot.facts.roll_leaf import RollLeaf
from idleonwikibot.models._core.base import Model

#: The inventory's behaviour, which opens the box.
INVENTORY = "scripts.ActorEvents_38"

#: The Guild Giftbox's item id.
GIFTBOX = "Quest38"

#: The attribute holding the inventory, whose used slot the branch tests.
INVENTORY_ORDER = "InventoryOrder"


def read_guild_giftbox(root: Node, source: bytes) -> Record:
    """``{"box": "Quest38", "outcomes": [...]}``, the roll reader's leaves.

    Raises:
        FactNotFound: If the handler does not test the box once, or its branch
            rolls nothing.
    """
    prototype = behaviour_prototype(root, source, INVENTORY)
    slots = {
        text_of(one["slot"], source)
        for one in matches(
            prototype,
            f'((binary_expression left: (string (string_fragment) @box) right: (_) @slot) (#eq? @box "{GIFTBOX}"))',
        )
        if strings_equal_to(one["slot"], INVENTORY_ORDER)
    }
    if len(slots) != 1:
        raise FactNotFound(f"{INVENTORY} tests {GIFTBOX} against {len(slots)} slots, not one")
    slot = slots.pop()
    leaves = RollReader(source, {slot: GIFTBOX}).leaves_of(tested_statements(prototype, source, slot, GIFTBOX))
    if not leaves:
        raise FactNotFound(f"{GIFTBOX}'s branch rolls nothing")
    return {"box": GIFTBOX, "outcomes": leaves}


class GuildGiftboxRecord(Model):
    """The ``guild_giftbox`` record."""

    box: str
    outcomes: list[RollLeaf]


GUILD_GIFTBOX = Fact(
    name="guild_giftbox",
    at=WHOLE_FILE,
    about="what a Guild Giftbox rolls, from the code that opens it",
    read=read_guild_giftbox,
    gives=GuildGiftboxRecord,
)
