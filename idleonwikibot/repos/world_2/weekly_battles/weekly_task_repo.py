"""WeeklyTask."""

from __future__ import annotations

from idleonwikibot.models.world_2.weekly_battles.weekly_task import WeeklyTask
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class WeeklyTaskRepo(Repository[WeeklyTask]):
    sections = ("WeeklyTASK",)
    place = Place("Weekly Battles")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = WeeklyTask.from_row(raw)
            except ValueError as error:
                self.version.problem(f"WeeklyTASK row {index}: {error}")
                continue
            self.add(f"{index}", row)
