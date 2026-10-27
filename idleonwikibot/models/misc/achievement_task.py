"""How each world's achievement task counts."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class AchievementTask(Model):
    """Task ``task`` of world ``w`` counts the completed achievements of block ``w``.

    A block holds ``per_world`` achievements; only the first ``counted`` are
    read, and a row named ``skipped`` (a filler) never counts.
    """

    task: Count
    per_world: Count
    counted: Count
    skipped: str

    def render(self) -> str:
        return f"task {self.task}"
