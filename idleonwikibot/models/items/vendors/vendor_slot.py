"""One slot of a shop's stock: what it sells there, for how much, and how many a day."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, ItemId, Numeric


class VendorSlot(Model):
    """An item a shop stocks, at its place in the shop.

    ``shop`` is the name of the map the shop stands on; ``price`` is ``BuyPrice``'s, the sell price
    times the rule's multiplier before the price bribe takes its share, None where the build's code
    holds no such rule; ``stock`` is ``ShopQTY``'s daily stock before ``ShopQtyBonus``.
    """

    slot: str
    shop: DisplayText
    number: Count
    item: ItemId
    price: Numeric | None = None
    stock: Count

    class Meta:
        match_on = "slot"
        show = ("slot",)
