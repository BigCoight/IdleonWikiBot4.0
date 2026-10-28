"""What a Zenith Market level costs."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class ZenithMarketCost(Model):
    """The game's rule (``facts.world_7.zenith_market.zenith_market_cost``).

    Level ``LV`` of a purchase costs ``LV + base * growth ** LV``, floored while
    below ``floor_below``; ``base`` and ``growth`` are the purchase's columns
    ``base_column`` and ``growth_column`` of ``ZenithMarket``.
    """

    base_column: int
    growth_column: int
    floor_below: Numeric

    def level(self, base: float, growth: float, level: int) -> float:
        """What raising the purchase from ``level`` costs."""
        cost = level + base * growth**level
        return float(math.floor(cost)) if cost < self.floor_below else cost

    def to_max(self, base: float, growth: float, most: int) -> float:
        """Every level from none to ``most``, summed."""
        return sum(self.level(base, growth, level) for level in range(most))

    def render(self) -> str:
        return f"LV + column {self.base_column} * column {self.growth_column} ** LV"
