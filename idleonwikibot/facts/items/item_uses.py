"""What an item hands out when used, where its use rolls: the Gem Envelope, the Skeleton Key.

The inventory's handler (``scripts.ActorEvents_38``) tests the used slot's item
(``"Quest71"==""+h.string(InventoryOrder[slot])``) and runs its use. An event box
sets a trigger and calls an open function, and is read by
:mod:`facts.events.event_boxes`; **an item whose use rolls in place** is read
here, by the roll reader in its item-use mode (:class:`~core.extract.rolls.RollReader`,
``uses=True``): each outcome is an item and quantity, or an account slot and
what it adds, with how many times a loop hands it out.

**A use is a roll when an outcome turns on a draw**: a draw range, a random
pick, or a random item, quantity or count. A use that draws only for something
else -- where a dialogue box stands -- hands out the same thing every time and
is left out, as is a card pack, which :mod:`facts.cards.card_packs.card_packs` reads.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.core.extract.rolls.common import (
    RANDOM_BETWEEN,
    RANDOM_FLOAT,
    RANDOM_INT,
)
from idleonwikibot.facts._core.roll_leaf import RollLeaf
from idleonwikibot.facts.cards.card_packs.card_packs import PACK
from idleonwikibot.facts.events.event_boxes import INVENTORY, TRIGGER
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.rolls import UsedRolls
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The engine's random calls, any of which makes a use a roll.
RANDOM = (RANDOM_INT, RANDOM_FLOAT, RANDOM_BETWEEN)


class Item(Model):
    """One of ``ItemUsesRecord.items``."""

    item: str
    outcomes: list[RollLeaf]


class ItemUsesRecord(Model):
    """The ``item_uses`` record."""

    items: list[Item]


ITEM_USES = Fact(
    name="item_uses",
    at=WHOLE_FILE,
    about="what an item hands out when its use rolls, with the chance of each outcome",
    read=UsedRolls(Screen(named=INVENTORY), skip=(PACK,), elsewhere=(TRIGGER.split(".")[-1],)),
    gives=ItemUsesRecord,
    place=Place("Items"),
)
