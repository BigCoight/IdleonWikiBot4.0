"""One thing an item coupon can give."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ItemCoupon(Model):
    """A pair from a coupon's list: the item and how many.

    Using `ItemsCoupon1` or `ItemsCoupon2` picks one pair of its list at random,
    each with the same chance, and drops that many of that item.
    """

    #: The coupon used, by internal id.
    coupon: str
    #: The pair's position in the coupon's list, from 0.
    index: Count
    #: The item given, by internal id.
    item: str
    quantity: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.coupon}: {self.quantity} x {self.item}"
