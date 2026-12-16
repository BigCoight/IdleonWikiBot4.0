"""One of Fractal Island's bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInText
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class FractalIslandBonus(Model, KeyedByIndex, WordsInText):
    """A bonus the island opens once a character has spent ``hours`` on it."""

    index: Count
    text: DisplayText
    hours: Numeric

    def render(self) -> str:
        return f"{self.text} ({self.hours:g} hours)"

    class Meta:
        hide = ("index",)
