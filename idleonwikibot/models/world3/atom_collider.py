"""AtomCollider."""

from __future__ import annotations

from idleonwikibot.models.base import column
from idleonwikibot.models.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models.types import Count, DisplayText, Numeric


class AtomCollider(BonusCurved):
    """One AtomCollider row."""

    name: DisplayText = column(0)
    growth_factor: Count = column(1)
    base_exponent: Numeric = column(2)
    base_cost: Count = column(3)
    bonus_per_lv: Count = column(4)
    desc: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return str(self.name)

    def own_curve(self) -> LevelCurve | None:
        """``Atoms[t] × AtomInfo[t][4]`` (``AtomCollider("AtomBonuses")``)."""
        return LevelCurve.per_level(self.bonus_per_lv)
