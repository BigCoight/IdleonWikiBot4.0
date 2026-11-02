"""One epilogue bonus of the Tome, unlocked by Anemone Coral levels."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class TomeEpilogueBonus(Model, WordsInBonus):
    """An epilogue bonus: what it boosts, its ceiling, and the score it starts at.

    ``Spelunky[20]`` holds the text and ``Spelunky[21]`` two numbers joined by
    ``|``. The game's ``LoreEpiBon`` rule takes the Tome score above
    :attr:`tome_score_threshold`, in hundreds, and turns it into a share of
    :attr:`bonus_max` that approaches the whole of it and never reaches it. The
    two field names follow that rule.

    Entry *i* is unlocked once the Anemone Coral of the Coral Reef is past level
    *i*, so the level that unlocks it is the index plus one.
    """

    #: The position in ``Spelunky[20]``, from 0.
    index: Count
    #: What the bonus boosts. ``|`` separates the multiplier mark from the
    #: bonus's name in some entries and is kept as the game wrote it.
    bonus: DisplayText
    #: The value the bonus approaches as the Tome score grows.
    bonus_max: Numeric
    #: The Tome score the bonus starts counting from.
    tome_score_threshold: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.bonus)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """An epilogue bonus by its number, from 1."""
        return BonusFace(name=str(self.index + 1), text=text)
