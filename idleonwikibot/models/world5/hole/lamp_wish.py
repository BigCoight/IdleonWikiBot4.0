"""LampWish."""

from __future__ import annotations

from idleonwikibot.models.base import Model, column
from idleonwikibot.models.types import DisplayText, Numeric


class LampWish(Model):
    """One LampWish row."""

    name: DisplayText = column(0)
    x1: Numeric = column(1)
    x2: Numeric = column(2)
    x3: Numeric = column(3)
    desc: DisplayText = column(4)

    class Meta:
        width = 5
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
