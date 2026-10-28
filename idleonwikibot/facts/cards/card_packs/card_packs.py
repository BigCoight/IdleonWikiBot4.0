"""What each card pack rolls, read from the code that opens it.

A card pack is opened in the inventory's handler (``scripts.ActorEvents_38``),
in a branch named by the pack's item::

    if ("CardPack1" == "" + h.string(InventoryOrder[slot])) { ...
        for (var i = 0; 3 > i;) { ... roll one card ... } }

**The shapes differ by pack** -- an ``if``, a branch two packs share and then
tell apart inside (``"CardPack5"==X || "CardPack3"==X``), a conditional -- so a
pack is read from every statement that tests its own item, with that test
known, as the event boxes are. Each pass of the loop rolls one card and its
border, so a pack is its number of passes and the outcomes of one pass, read
by the roll reader (:mod:`core.extract.rolls`). A test of the pass number (``3 != u``, a last
card that is always a boss card) is kept as a state test on the outcomes it
decides. A pack the handler opens through an event-box function is read with
the event boxes.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.roll_leaf import RollLeaf
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.rolls import LoopedRolls
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The inventory's behaviour, which opens the packs.
INVENTORY = "scripts.ActorEvents_38"

#: The item ids of card packs share this prefix.
PACK = "CardPack"


class Pack(Model):
    """One of ``CardPacksRecord.packs``."""

    pack: str
    passes: int
    outcomes: list[RollLeaf]


class CardPacksRecord(Model):
    """The ``card_packs`` record."""

    packs: list[Pack]


CARD_PACKS = Fact(
    name="card_packs",
    at=WHOLE_FILE,
    about="what each card pack rolls per card, and how many cards it rolls",
    read=LoopedRolls(Screen(named=INVENTORY), PACK, into="packs", key="pack"),
    gives=CardPacksRecord,
    place=Place("Card Packs"),
)
