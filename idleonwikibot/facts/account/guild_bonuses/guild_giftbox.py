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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.roll_leaf import RollLeaf
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.rolls import ItemRoll
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The inventory's behaviour, which opens the box.
INVENTORY = "scripts.ActorEvents_38"

#: The Guild Giftbox's item id.
GIFTBOX = "Quest38"

class GuildGiftboxRecord(Model):
    """The ``guild_giftbox`` record."""

    box: str
    outcomes: list[RollLeaf]


GUILD_GIFTBOX = Fact(
    name="guild_giftbox",
    at=WHOLE_FILE,
    about="what a Guild Giftbox rolls, from the code that opens it",
    read=ItemRoll(Screen(named=INVENTORY), GIFTBOX, key="box"),
    gives=GuildGiftboxRecord,
    place=Place("Guild Bonuses"),
)
