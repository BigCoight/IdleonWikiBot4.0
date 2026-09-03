"""One thing the gem shop sells."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric

#: The shop's own name on a slot it draws nothing in.
EMPTY_SLOT = "NAME_OF_ITEM"


class GemShopItem(Model):
    """A purchasable, and which section of the shop sells it.

    The section is not on the row: `MTXinfo` is a grid of groups and lists, and
    a purchasable's place in that grid is the only thing that says which section
    it is in. The names come from `overrides/tables/gem_shop.toml`.
    """

    item: str = at(0)
    #: The shop's own name for the purchase, which is often not the item's.
    shop_name: DisplayText = at(1)
    description: DisplayText = at(2)
    #: `MaybeNumeric`: the shop's unwritten rows read `GemCostNum` where a
    #: price belongs, and a price of nothing is not a price of zero.
    cost: MaybeNumeric = at(3)
    x1: MaybeNumeric = at(4)
    max_purchases: Count = at(5)
    quantity: Count = at(6)
    cost_increment: MaybeNumeric = at(7)

    #: The shop tab the section sits on: Oddities, Usables or Bonuses.
    tab: str = ""
    #: The section that sells it, from `overrides/tables/gem_shop.toml`.
    section: str = ""
    #: Which slot of that section, counting from one.
    #:
    #: The shop is a grid of fixed-size lists and a purchasable's slot is where
    #: it is drawn. Carried so a slot the game fills later lands where the game
    #: puts it rather than at the end.
    slot: int = 0

    class Meta:
        width = 8
        match_on = "shop_name"

    @property
    def sold(self) -> bool:
        """Whether the game actually sells this slot.

        The shop's lists are a fixed eight slots and the unused ones are
        shipped filled in: `NAME_OF_ITEM` for a name, `DESCRIPTION OF ITEM`
        for a description. 33 of the 144 slots are these.

        **Read the shop's name, not the item id.** The empty slots hold two
        different item ids, `Blank` and `EquipmentHats1`, and `Blank` is also
        the id on a real purchasable -- the Deathblossom Pendant -- so an item
        id of `Blank` would drop something the shop sells.
        """
        return str(self.shop_name) != EMPTY_SLOT

    def render(self) -> str:
        return f"{self.shop_name} ({self.cost})"
