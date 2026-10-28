"""What reading a Birthday Card hands out, from the code that uses it.

The inventory's handler (``scripts.ActorEvents_38``) uses the card in place, in
a branch it shares with the two Resource Coupons::

    else if ("Quest25" == slot || "ItemsCoupon1" == slot || "ItemsCoupon2" == slot) {
        if ("ItemsCoupon1" == slot) { ... }
        else "Quest25" == slot
            ? 1 == c.randomInt(1, 75) ? DropSomething("SmithingRecipes1", 0, 23, ...)
                                      : DropSomething("Grasslands1", 1, ...)
            : ...

one pick, each arm a drop. The roll reader (:mod:`core.extract.rolls`) reads the
branch with the used slot known to hold the card, so the coupons' arms are
settled away rather than read as the card's.

**The shared branch is why the general item-use reader leaves the card out**:
that reader dispatches on a test of one item, and this one tests three. Reading
it there would make the coupons item uses too, and through them item sources.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.roll_leaf import RollLeaf
from idleonwikibot.facts.events.event_boxes import INVENTORY
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.rolls import ItemRoll
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The Birthday Card's item id.
CARD = "Quest25"


class BirthdayCardRecord(Model):
    """The ``birthday_card`` record."""

    item: str
    outcomes: list[RollLeaf]


BIRTHDAY_CARD = Fact(
    name="birthday_card",
    at=WHOLE_FILE,
    about="what reading a Birthday Card drops, from the code that uses it",
    read=ItemRoll(Screen(named=INVENTORY), CARD, uses=True),
    gives=BirthdayCardRecord,
    place=Place("Events"),
)
