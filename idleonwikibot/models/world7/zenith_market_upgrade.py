"""ZenithMarket."""

from __future__ import annotations

from idleonwikibot.models.base import column
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ZenithMarketUpgrade(BonusCurved):
    """One Zenith Market upgrade.

    The four columns between the name and the description were read off the
    game's own logic and the developer's notes agree with all four: `Base Cost`,
    `cost scale 1.N^lv`, `Max LV`, `Bonus per LV`.
    """

    name: DisplayText = column(0)
    unlock_cost: Numeric = column(1)
    cost_exponent: Numeric = column(2)
    max_level: Count = column(3)
    bonus_per_level: Numeric = column(4)
    #: The developer's notes: `filler`. `1` on all 11 rows.
    filler: Count = column(5)
    description: DisplayText = column(6)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return str(self.name)

    def own_curve(self) -> LevelCurve | None:
        """``floor(ZenithMarket[t][4] × level)`` (``Spelunk("ZenithMarketBonus")``)."""
        return LevelCurve.per_level(self.bonus_per_level)
