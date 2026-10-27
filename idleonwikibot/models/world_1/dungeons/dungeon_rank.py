"""Dungeon ranks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class DungeonRank(Model):
    """A Dungeon rank the game ships an icon for, and that icon's asset name."""

    rank: Count
    icon: str

    class Meta:
        match_on = "rank"

    def render(self) -> str:
        return f"Rank {self.rank}"
