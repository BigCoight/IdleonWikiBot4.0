"""One of the bonuses Summoning victories add to."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, without_marks
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText


class SummoningWinBonus(Model, WordsInDescription, KeyedByIndex):
    """One of the bonuses Summoning victories add to.

    Read from entries 6 of the ragged ``SummonEnemies`` list, in step.
    """

    #: The position within each entry, from 0.
    index: Count
    #: What the bonus boosts; `{` and `<` are its amount.
    description: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A winner bonus, its display mark dropped."""
        return BonusFace(text=without_marks(text, "<"))
