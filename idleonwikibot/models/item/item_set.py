"""One item's place in one of the game's equipment sets."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText, Numeric, ShippedName


class ItemSet(Model):
    """An item, a set it belongs to, and what wearing the set gives.

    **The game's own `EquipmentSets`, not a grouping worked out from names.**
    An earlier version of this read the first word of every display name and
    called four items sharing one a set -- so `Green Headband` and its
    neighbours became a `Green` set that the game has never had, and `Amarok`
    was right only by coincidence. The section holds 19 sets, their members and
    their bonus, and the wiki's own hand-written list of set effects turns out
    to be a transcription of it.

    **A row is a membership, not an item.** Two items are in more than one set --
    `WorshipSkull2` in Copper, Iron and Gold, `EquipmentPunching11` in Godshard
    and Secret -- so the item alone cannot address a row.
    """

    #: ``Copper:EquipmentHats17``. The pair, because neither half is unique.
    key: str
    item: str
    set_name: str
    #: Which of the section's three groups the item sits in: the armour, the
    #: tools, or the weapons. The game lists them separately and a set can have
    #: any combination -- Amarok is four pieces of armour and nothing else.
    slot: str
    #: How many items the whole set holds, across all three groups.
    members: Numeric
    #: How many of the set's tools must be worn with it, and how many of its
    #: weapons. Every armour piece is always required. The game's own count of
    #: parts is the armour plus these two.
    tools_needed: Numeric = 0
    weapons_needed: Numeric = 0
    #: The number the effect's mark stands for. 60 for Copper, and the sentence
    #: reads ``+{% Mining and Chopping Efficiency``.
    bonus: Numeric
    #: What the set gives, **with the game's mark left in**, as every other
    #: description here keeps it: filling one in is the presentation layer's
    #: business and it needs the bonus beside it to do so.
    effect: DisplayText = ""
    display_name: ShippedName = None

    class Meta:
        match_on = "key"
        #: `item` and `display_name` both name the item the row sits on, and
        #: `key` has already said it along with the set.
        hide = ("item", "display_name", "key", "slot")

    def render(self) -> str:
        return f"{self.item}: {self.set_name}"
