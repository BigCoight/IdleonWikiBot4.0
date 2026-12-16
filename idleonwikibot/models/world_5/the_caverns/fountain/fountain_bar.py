"""A bar of the Fountain that a Fountain upgrade adds, and what it needs to fill."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusGrant


class FountainBar(Model):
    """A Fountain bar, by the ``t`` the bar rules take: the upgrade that adds it (its water, index and
    name), and the bonuses the bar's own branch of `FountainBar_Speed` reads, none where nothing raises it."""

    bar: Count
    water: Count
    index: Count
    name: DisplayText
    sources: list[StatBonusGrant] = []

    def render(self) -> str:
        return f"bar {self.bar}: {self.name}, {len(self.sources)} source(s)"


class FountainBarFill(FountainBar):
    """A Fountain bar with what it needs to fill (`FountainBar_REQ`) and its fill per second on a fresh account
    (`FountainBar_Speed`): the screen adds the speed to the bar each second, a fifth each 200 ms."""

    needs: float | None = None
    per_second: float | None = None
