"""GamingUpgrade."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import Count, DisplayText


class GamingUpgrade(Model):
    """One GamingUpgrade row."""

    name: DisplayText = column(0)
    x1: Count = column(1)
    x2: Count = column(2)
    x3: Count = column(3)
    x4: Count = column(4)
    desc: DisplayText = column(5)

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
