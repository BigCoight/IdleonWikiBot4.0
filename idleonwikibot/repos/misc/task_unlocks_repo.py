"""The recipes each world's tasks unlock."""

from __future__ import annotations

from idleonwikibot.models.misc.task_unlock import TaskUnlock, TaskUnlocks
from idleonwikibot.repos.base import Repository


class TaskUnlocksRepo(Repository[TaskUnlocks]):
    """`TaskUnlocks`, keyed by world.

    Seven worlds, each a list of merit tiers, each tier a list of three-column
    rows -- 227 unlocks in total on 1.20a.

    3.0 had a bare `return` in the middle of this loop, guarded on an item name
    of `EquipmentHats1`: hitting it would have abandoned the whole build, losing
    every world after the one it was in as well as the rest of that one. No row
    on 1.20a trips it, so it never fired, but nothing about the guard was
    reported either -- it is not reproduced.
    """

    sections = ("TaskUnlocks",)
    category = "Misc"

    def build(self) -> None:
        for world, tiers in enumerate(self.section()):
            unlocked = []
            for tier, rows in enumerate(tiers):
                built = []
                for position, row in enumerate(rows):
                    try:
                        built.append(TaskUnlock.from_row(row))
                    except ValueError as error:
                        self.version.problem(
                            f"TaskUnlocks[{world}][{tier}] row {position}: {error}"
                        )
                unlocked.append(built)
            self.add(str(world), TaskUnlocks(world=world, tiers=unlocked))
