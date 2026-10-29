"""WeeklyTask."""

from __future__ import annotations

from idleonwikibot.models.world_2.weekly_battles.weekly_task import WeeklyTask
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class WeeklyTaskRepo(Repository[WeeklyTask]):
    rows = Section(WeeklyTask, "WeeklyTASK")
    place = Place("Weekly Battles")

    def build(self) -> None:
        self.add_rows(self.rows)
