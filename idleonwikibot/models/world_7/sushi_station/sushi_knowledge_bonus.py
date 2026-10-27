"""What a sushi's knowledge gives per knowledge level, from the game's own rule."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class SushiKnowledgeBonus(Model):
    """One sushi's knowledge bonus for one knowledge level.

    ``SushiStuff("KnowledgeBonusSpecific")`` is the type's base value times the
    sushi's knowledge level, times ``min(2, 1 + perfected)``, times a factor
    that grows with the sushi's tier. **The base value alone is not the
    sushi's bonus per level**: a tier-20 sushi of a base-10 type gives 16.33
    a level, and twice that once perfected. The Seared Knowledge multiplier
    the Bonus screen applies on top reads a save and is not here.
    """

    #: The sushi's row in the game's own table, from 0 (its tier less one).
    index: Count
    #: The bonus one knowledge level gives a sushi that is not perfected.
    per_level: Numeric
    #: The same once the sushi is perfected.
    perfected_per_level: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"sushi {self.index}: {self.per_level:g} per level ({self.perfected_per_level:g} perfected)"
