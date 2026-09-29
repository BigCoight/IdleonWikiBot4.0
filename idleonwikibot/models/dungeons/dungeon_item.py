"""Dungeon RNG items."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class DungeonItem(Model):
    """One RNG item, picked up inside a dungeon and levelled as you go."""

    name: DisplayText
    bonus: str
    increment: Numeric
    rarity: str
    description: DisplayText
    level_text: DisplayText
    base_value: Numeric
    max_level: Count
    #: The achievement whose completion unlocks the item (`UnlockinRNGitems`).
    #: `None` for an item no achievement unlocks: the table holds 0 there, and
    #: the game then says only "How TF should I know".
    unlock_achievement: DisplayText | None = None

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
