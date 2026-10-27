"""One of Bubba's Charisma attributes."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BubbaCharisma(Model):
    """One of Bubba's Charisma attributes.

    Read from entries 36, 35, 37 of the ragged ``Spelunky`` list, in step.
    """

    #: The position within each entry, from 0.
    index: Count
    #: The attribute's name.
    name: DisplayText
    #: What it boosts; `{` and `}` are its bonus.
    description: DisplayText
    #: What `Bubbastuff("CharismaBonus", n)` scales.
    bonus: Numeric

    class Meta:
        match_on = "index"
        title = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
