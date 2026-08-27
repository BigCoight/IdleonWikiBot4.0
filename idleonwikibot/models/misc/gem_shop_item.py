"""One thing the gem shop sells."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import (
    Count,
    DisplayText,
    MaybeNumeric,
    ShippedName,
)


class GemShopItem(Model):
    """A purchasable, and which section of the shop sells it.

    The section is not on the row: `MTXinfo` is a grid of groups and lists, and
    a purchasable's place in that grid is the only thing that says which section
    it is in. The names come from `overrides/gem_shop.toml`.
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

    section: str = ""
    #: The item's shipped name, where the purchase is an item the game defines.
    display_name: ShippedName = None

    class Meta:
        width = 8
        match_on = "shop_name"

    def render(self) -> str:
        return f"{self.shop_name} ({self.cost})"
