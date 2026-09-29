"""Sigil."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class AlchemySigil(Model):
    """One row of the game's SigilDesc data."""

    name: DisplayText = column(0)
    unlock_cost: Count = column(1)
    boost_cost: Count = column(2)
    unlock_bonus: Numeric = column(3)
    boost_bonus: Numeric = column(4)
    filler: DisplayText = column(5)
    desc: DisplayText = column(6)
    x1: Count | None = column(7, default=None)
    x2: Count | None = column(8, default=None)
    x3: Count | None = column(9, default=None)
    x4: Count | None = column(10, default=None)
    x5: Count | None = column(11, default=None)
    x6: Count | None = column(12, default=None)

    class Meta:
        width = 13
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
