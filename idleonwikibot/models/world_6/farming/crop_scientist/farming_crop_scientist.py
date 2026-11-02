"""One of the Crop Scientist's bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText


class FarmingCropScientist(Model, WordsInDescription, KeyedByIndex):
    """One of the Crop Scientist's bonuses.

    Read from entries 31 of the ragged ``NinjaInfo`` list, in step.
    """

    #: The position within each entry, from 0.
    index: Count
    #: What the bonus boosts; `{` or `}` is its amount.
    description: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)
