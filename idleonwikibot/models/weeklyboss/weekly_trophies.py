"""How many Trophies each Weekly Battles difficulty pays."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class WeeklyTrophies(Model):
    """``floor(base + (difficulty + offset) / per)`` plus two Equinox clouds' bonuses."""

    base: Count
    offset: Count
    per: Count
    #: The Equinox clouds whose bonuses add to every payment.
    clouds: list[Count]
    difficulties: Count

    def at(self, difficulty: int) -> int:
        """The Trophies the difficulty pays, the clouds' bonuses at 0."""
        return (self.base * self.per + difficulty + self.offset) // self.per

    def render(self) -> str:
        return ", ".join(str(self.at(d)) for d in range(1, self.difficulties + 1))
