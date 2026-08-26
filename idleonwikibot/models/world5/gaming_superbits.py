"""GamingSuperbits."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText


class GamingSuperbit(Model):
    """One GamingSuperbits row."""

    description: DisplayText = column(0)
    x1: Count = column(1)
    x2: Count = column(2)
    name: DisplayText = column(3)

    class Meta:
        width = 4
        match_on = "description"

    def render(self) -> str:
        return str(self.description)
