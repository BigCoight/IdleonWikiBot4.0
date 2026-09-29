"""Summoning upgrades."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class SummoningUpgrade(Model):
    """One node of the summoning upgrade board.

    Source row, twelve columns. The first three place the node on screen::

        427  171  0  White_Essence_Champ  10  1.12  5  0  9999  -1  1  +{%_White_Essence...
    """

    screen_x: Count = column(0)
    screen_y: Count = column(1)
    colour: Count = column(2)
    name: DisplayText = column(3)
    cost: Count = column(4)
    cost_exponent: Numeric = column(5)
    bonus_quantity: Numeric = column(6)
    summon_level_req: Count = column(7)
    max_level: Count = column(8)
    id_req: Count = column(9)
    bonus: DisplayText = column(11)

    class Meta:
        width = 12
        match_on = "name"

    def render(self) -> str:
        return self.name
