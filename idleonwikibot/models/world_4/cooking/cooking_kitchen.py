"""One kitchen: what it costs and which spices its upgrades take."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class CookingKitchen(Model):
    """A kitchen's coin price and the spice each of its three upgrades costs.

    The spices are the game's indexes (its ``CookingSpice<n>`` images); the
    game names them in no text, so a page labels them itself.
    """

    #: The kitchen's number, from 0.
    kitchen: Count
    #: ``CookingR("CookingNewKitchenCoinCost", kitchen)``; `None` for kitchen 0,
    #: which the price chain does not name.
    coin_cost: Numeric | None = None
    #: ``CookingR("CookingUpgSpiceCostType", kitchen, upgrade)`` for the speed,
    #: fire and luck upgrades.
    speed_spice: Count
    fire_spice: Count
    luck_spice: Count

    class Meta:
        match_on = "kitchen"

    def render(self) -> str:
        return f"kitchen {self.kitchen}: {self.coin_cost}"
