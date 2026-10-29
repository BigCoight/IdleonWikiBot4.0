"""The weekly bosses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_2.weekly_battles.weekly_boss import WeeklyBoss
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.overrides.constants.world_2.weekly_battles import FIRST_TASK
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.weekly_battles.weekly_task_repo import WeeklyTaskRepo

#: The three columns holding indices into `WeeklyTASK`.
LAST_TASK = section_column(3)


class WeeklyBossRepo(Repository[WeeklyBoss]):
    """`WeeklyBOSS`, keyed by the boss's name.

    Depends on `WeeklyTaskRepo` only to check the indices point at tasks that
    exist -- an index past the end is reported rather than published as a link
    to nothing. The tasks themselves stay in their own repository.
    """

    bosses = Section(Texts, "WeeklyBOSS")
    place = Place("Weekly Battles")

    tasks: WeeklyTaskRepo

    def build(self) -> None:
        available = len(self.tasks.as_list)
        for index, entry in self.bosses.items():
            row = entry.values
            indices = [int(row[n]) for n in range(FIRST_TASK, LAST_TASK + 1)]
            missing = [n for n in indices if not 0 <= n < available]
            if missing:
                self.version.problem(
                    f"WeeklyBOSS[{index}] ({row[0]!r}) draws tasks {missing}, "
                    f"which WeeklyTASK has not got -- it holds {available}"
                )
            try:
                boss = WeeklyBoss.from_row(row, task_indices=indices)
            except ValueError as error:
                self.version.problem(f"WeeklyBOSS row {index}: {error}")
                continue
            self.add(str(boss.name), boss)
