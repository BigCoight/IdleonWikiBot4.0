"""Feather."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric


class Feather(Model):
    """One row of the game's Owlz data."""

    name: DisplayText = column(0)
    x1: Numeric = column(1)
    x2: Numeric = column(2)
    x3: DisplayText = column(3)
    bonus1: DisplayText = column(4)
    bonus2: DisplayText = column(5)
    x4: Numeric | None = column(6, default=None)

    class Meta:
        width = 7
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
