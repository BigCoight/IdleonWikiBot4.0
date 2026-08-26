"""Ninja knowledge upgrades."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric, Numeric


class NinjaUpgrade(Model):
    """One ninja knowledge upgrade.

    Source row, twelve columns. The first four are its box on screen::

        382  45  21  11  Centurion_Lineage  5  Each_Ninja_Knowledge...  2  1.31  0  308  17
    """

    screen_x: Count = column(0)
    screen_y: Count = column(1)
    width: Count = column(2)
    height: Count = column(3)
    name: DisplayText = column(4)
    # 'filler' on the game's unfinished template row.
    bonus_per_level: MaybeNumeric = column(5)
    bonus: DisplayText = column(6)
    cost_base: Numeric = column(7)
    cost_exponent: Numeric = column(8)
    unlock_id: Count = column(9)
    icon_x: Count = column(10)
    icon_y: Count = column(11)

    class Meta:
        width = 12
        match_on = "name"

    def render(self) -> str:
        return self.name
