"""ZenithMarket."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ZenithMarketUpgrade(BonusCurved, WordsInDescription):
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
        #: ``ZenithMarketCost``.
        costs = (
            Cost(formula="floor(L + {unlock_cost} * pow({cost_exponent}, L))", currency="Zenith Cluster", levels="max_level"),
        )

    def render(self) -> str:
        return str(self.name)

    #: ``floor(ZenithMarket[t][4] × level)`` (``Spelunk("ZenithMarketBonus")``).
    level_times: ClassVar[str] = "bonus_per_level"
