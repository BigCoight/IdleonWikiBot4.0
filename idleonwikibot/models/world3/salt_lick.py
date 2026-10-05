"""SaltLick."""

from __future__ import annotations

from idleonwikibot.models.base import column
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric, ShippedName


class SaltLick(BonusCurved):
    """One SaltLick row."""

    item: DisplayText = column(0)
    desc: DisplayText = column(1)
    base_cost: Count = column(2)
    base_bonus: Numeric = column(3)
    max_level: Count = column(4)
    cost_inc: Numeric = column(5)

    #: The upgrade item's shipped name -- `Refinery1` is `Redox Salts`.
    display_name: ShippedName = None

    class Meta:
        width = 6
        match_on = "item"

    def render(self) -> str:
        return str(self.item)

    def own_curve(self) -> LevelCurve | None:
        """``level × SaltLicks[e][3]`` (``SaltLick``)."""
        return LevelCurve.per_level(self.base_bonus)
