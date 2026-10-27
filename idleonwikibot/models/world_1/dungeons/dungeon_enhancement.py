"""Dungeon enhancement rolls."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import DisplayText, Numeric


class DungeonEnhancement(Model):
    """One enhancement a dungeon item can roll, with the range it rolls in."""

    effect: DisplayText = column(0)
    minimum: Numeric = column(1)
    maximum: Numeric = column(2)
    #: Which of the section's groups it came from; the game keeps them apart.
    tier: int = 0

    class Meta:
        width = 3
        match_on = "effect"

    def render(self) -> str:
        return self.effect
