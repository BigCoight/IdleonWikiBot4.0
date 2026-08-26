"""Companion."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText, Numeric


class Companion(Model):
    """One row of the game's CompanionDB data."""

    id: DisplayText = column(0)
    desc: DisplayText = column(1)
    bonus: Numeric = column(2)
    x1: Count = column(3)
    x2: Count = column(4)
    x3: Count = column(5)
    x4: Count = column(6)
    x5: Count = column(7)

    class Meta:
        width = 8
        match_on = "id"

    def render(self) -> str:
        return str(self.id)
