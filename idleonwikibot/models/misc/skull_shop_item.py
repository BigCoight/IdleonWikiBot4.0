"""SkullShop."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText


class SkullShopItem(Model):
    """One SkullShop row."""

    description: DisplayText = column(0)
    base_cost: Count = column(1)
    cost_inc: Count = column(2)
    reward_id: DisplayText = column(3)
    qty: Count = column(4)

    class Meta:
        width = 5
