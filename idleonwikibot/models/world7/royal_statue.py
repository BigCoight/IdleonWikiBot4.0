"""A Royal Statue of the Armory: what it boosts and how its bonus grows."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class RoyalStatue(Model):
    """A Royal Statue of the Armory: what it boosts and how its bonus grows.

    Read from entries 40, 41, 42 of the ragged ``Research`` list, in step.
    """

    #: The position within each entry, from 0.
    index: Count
    #: What the statue boosts; `{` and `}` are its bonus.
    description: DisplayText
    #: The bonus at level 1.
    base_bonus: Numeric
    #: What each level past the first adds.
    bonus_per_level: Numeric

    class Meta:
        match_on = "index"

    def render(self) -> str:
        return str(self.description)
