"""Night Market upgrades."""

from __future__ import annotations

from idleonwikibot.models.base import column
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class FarmingMarketUpgrade(BonusCurved):
    """One Night Market upgrade.

    Source row, nine columns::

        LAND_PLOTS  You_get_{_extra_plots_of_land...  0 2 2 2 0 20 1
    """

    name: DisplayText = column(0)
    bonus: DisplayText = column(1)
    crop_id: Count = column(2)
    crop_id_increment: Numeric = column(3)
    cost: Count = column(4)
    cost_exponent: Numeric = column(5)
    crop_req: Count = column(6)
    max_level: Count = column(7)
    bonus_per_level: Numeric = column(8)

    class Meta:
        width = 9
        match_on = "name"
        hide = ("crop_id", "crop_id_increment")

    def render(self) -> str:
        return self.name

    def own_curve(self) -> LevelCurve | None:
        """The bonus is the level times this."""
        return LevelCurve.per_level(self.bonus_per_level)
