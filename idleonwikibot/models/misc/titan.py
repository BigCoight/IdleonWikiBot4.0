"""Titans: the giant-monster spawns."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText


class Titan(Model):
    """One titan.

    Row, thirteen columns wide. Only the first is settled by anything in the
    bundle -- the monster it is a titan of -- so the rest keep neutral names
    rather than invented ones.
    """

    monster: DisplayText = column(0)
    x1: Count = column(1)
    x2: Count = column(2)
    x3: Count = column(3)
    x4: Count = column(4)
    x5: Count = column(5)
    x6: Count = column(6)
    x7: Count = column(7)
    x8: Count = column(8)
    x9: Count = column(9)
    x10: Count = column(10)
    x11: Count = column(11)
    x12: Count = column(12)

    class Meta:
        width = 13
        match_on = "monster"

    def render(self) -> str:
        return self.monster
