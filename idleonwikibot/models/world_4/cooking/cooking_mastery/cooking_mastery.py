"""A Cooking Mastery flavour, spent with pink points."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInText
from idleonwikibot.models._core.types import Numeric


class CookingMasteryFlavour(Model, KeyedByIndex, WordsInText):
    """One flavour: its name, what a level adds, the rank that unlocks it, and
    the game's hover for it (``{`` is the amount at the flavour's level)."""

    index: int
    name: str
    per_level: Numeric
    rank: Numeric
    text: str

    def render(self) -> str:
        return f"{self.name}: {self.per_level} per level from rank {self.rank:g}"

    class Meta:
        hide = ("index",)
