"""GuildBonus."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class GuildBonus(Model):
    """One GuildBonus row."""

    name: DisplayText = column(0)
    x_pos: Count = column(1)
    y_pos: Count = column(2)
    bonus: DisplayText = column(3)
    x1: Numeric = column(4)
    x2: Numeric = column(5)
    func: DisplayText = column(6)
    max_level: Count = column(7)
    req_index: Count = column(8)
    req_level: Count = column(9)
    gp_base_cost: Count = column(10)
    gp_increase: Count = column(11)

    class Meta:
        width = 12
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
