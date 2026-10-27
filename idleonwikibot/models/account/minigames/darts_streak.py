"""A Throwy Darts reward for bullseyes in a row."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class DartsStreak(Model):
    """A reward for bullseyes in a row: paid on every :attr:`every`-th in a row.

    Rewards are not exclusive: a streak that is a multiple of two rewards' counts
    is paid both.
    """

    every: Count
    lives: Numeric
    points: Numeric
    items: list[str] = []

    class Meta:
        match_on = "every"

    def render(self) -> str:
        return f"every {self.every}: +{self.lives} lives, +{self.points} points"
