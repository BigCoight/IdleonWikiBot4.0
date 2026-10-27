"""One level of one of Gaming's Fertilizer upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class GamingFertilizerLevel(Model):
    """What a Fertilizer upgrade gives at a level, and what its next level costs.

    ``upgrade`` is the upgrade's row in ``GamingUpgrades``: 0 Sprout Value,
    1 Sprout Speed, 2 Sprout Capacity. ``level`` is the level owned
    (``Gaming[upgrade + 1]``).
    """

    upgrade: Count
    level: Count
    #: ``GamingStatType("FertilizerUpgCosts", upgrade)`` at this level, in bits:
    #: the price of the level after it.
    cost: Numeric
    #: The upgrade's effect at this level with every other bonus at none:
    #: ``SproutValueBase`` in bits, ``SproutGrowthTime`` in seconds, or
    #: ``SproutCapacity`` in sprouts.
    effect: Numeric
    #: The last level that changes the effect, where the game caps it
    #: (Sprout Capacity's 24 sprouts); None for an upgrade with no cap.
    max_level: Count | None = None

    def render(self) -> str:
        return f"upgrade {self.upgrade} level {self.level}: {self.effect}, next {self.cost}"
