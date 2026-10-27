"""One of the Gaming snail's ranks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class GamingSnailRank(Model):
    """The name the gaming screen gives the snail at a level.

    The screen draws the name followed by ``_Snail_-_Lv.`` and the level.
    """

    level: Count
    name: DisplayText

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: {self.name}"
