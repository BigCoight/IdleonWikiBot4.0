"""AtomCollider."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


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

    #: ``Atoms[t] × AtomInfo[t][4]`` (``AtomCollider("AtomBonuses")``).
    level_times: ClassVar[str] = "bonus_per_lv"
