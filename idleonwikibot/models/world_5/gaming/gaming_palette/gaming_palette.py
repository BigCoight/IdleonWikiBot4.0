"""GamingPalette."""

from __future__ import annotations

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class GamingPalette(BonusCurved):
    """One row of the game's GamingPalette data."""

    red: Count = column(0)
    green: Count = column(1)
    blue: Count = column(2)
    name: DisplayText = column(3)
    bonus_value: Count = column(4)
    uses_decay: Count = column(5)
    level_up_base: Count = column(6)
    level_up_exponent: Numeric = column(7)
    unlock_chance_base: Count = column(8)
    #: The developer's notes: `filler`. `9` on all 37 rows.
    filler: Count = column(9)
    bonus: DisplayText = column(10)

    class Meta:
        width = 11
        match_on = "name"
        #: A colour is levelled by luck: how many tries a level takes on average.
        costs = (Cost(
            formula="{level_up_base} * pow(max(1.2, {level_up_exponent} - 0.05), L)", label="Tries per level",
        ),)

    def render(self) -> str:
        return str(self.name)
