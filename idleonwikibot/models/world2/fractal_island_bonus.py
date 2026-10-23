"""One of Fractal Island's bonuses."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class FractalIslandBonus(Model):
    """A bonus the island opens once a character has spent ``hours`` on it."""

    index: Count
    text: DisplayText
    hours: Numeric

    def render(self) -> str:
        return f"{self.text} ({self.hours:g} hours)"

    class Meta:
        hide = ("index",)
