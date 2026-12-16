"""The recipes each world's tasks unlock."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import TextRows
from idleonwikibot.models.account.tasks.task_unlock import TaskUnlock, TaskUnlocks
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class TaskUnlockRepo(Repository[TaskUnlocks]):
    """`TaskUnlocks`, keyed by world.

    Seven worlds, each a list of merit tiers, each tier a list of three-column
    rows -- 227 unlocks in total on 1.20a.

    **Nothing returns out of the middle of this loop.** A bare `return` guarded
    on an item name abandons the whole build, losing every world after the one it
    is in as well as the rest of that one -- and does it silently, on whichever
    build first ships a row that trips it.
    """

    worlds = Section(TextRows, "TaskUnlocks", grouped=True)
    place = Place("Tasks", plumbing=True)

    def build(self) -> None:
        for held in self.worlds:
            world = held.position
            unlocked = []
            for tier, rows in held.rows.items():
                built = []
                for position, row in enumerate(rows.values):
                    try:
                        built.append(TaskUnlock.from_row(row))
                    except ValueError as error:
                        self.version.problem(
                            f"TaskUnlocks[{world}][{tier}] row {position}: {error}"
                        )
                unlocked.append(built)
            self.add(str(world), TaskUnlocks(world=world, tiers=unlocked))
