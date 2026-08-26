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

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return self.name
