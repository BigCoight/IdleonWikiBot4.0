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
from idleonwikibot.facts.misc.event_boxes import INVENTORY, INVENTORY_ORDER
from idleonwikibot.facts.roll_leaf import RollLeaf
from idleonwikibot.models._core.base import Model

#: The Birthday Card's item id.
CARD = "Quest25"


def read_birthday_card(root: Node, source: bytes) -> Record:
    """``{"item": "Quest25", "outcomes": [...]}``, the roll reader's leaves.

    Raises:
        FactNotFound: If the handler does not test the card against one slot,
            or its branch drops nothing.
    """
    prototype = behaviour_prototype(root, source, INVENTORY)
    slots = {
        text_of(one["slot"], source)
        for one in matches(
            prototype,
            f'((binary_expression left: (string (string_fragment) @item) right: (_) @slot) (#eq? @item "{CARD}"))',
        )
        if strings_equal_to(one["slot"], INVENTORY_ORDER)
    }
    if len(slots) != 1:
        raise FactNotFound(f"{INVENTORY} tests {CARD} against {len(slots)} slots, not one")
    slot = slots.pop()
    leaves = RollReader(source, {slot: CARD}, uses=True).leaves_of(
        tested_statements(prototype, source, slot, CARD)
    )
    if not leaves:
        raise FactNotFound(f"{CARD}'s branch drops nothing")
    return {"item": CARD, "outcomes": leaves}


class BirthdayCardRecord(Model):
    """The ``birthday_card`` record."""

    item: str
    outcomes: list[RollLeaf]


BIRTHDAY_CARD = Fact(
    name="birthday_card",
    at=WHOLE_FILE,
    about="what reading a Birthday Card drops, from the code that uses it",
    read=read_birthday_card,
    gives=BirthdayCardRecord,
)
