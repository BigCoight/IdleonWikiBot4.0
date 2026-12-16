"""The task board's task descriptions."""

from __future__ import annotations

import re

from idleonwikibot.models._core.plain_values import Texts, maybe_number_of, number_of
from idleonwikibot.models.account.tasks.task import Task
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The five columns before the run of thresholds.
NAME = section_column(0)
DESCRIPTION = section_column(1)
LEVEL_TEXT = section_column(2)
POINTS_BASE = section_column(3)
SECOND_LINE = section_column(4)

#: What every row but one is. The exception is reported, and read as the game
#: reads it.
FULL_WIDTH = section_column(15)

#: The leading number of a text, as the game's number conversion takes it
#: (``2|0|Filler_lol`` is 2).
#: The tasks whose target at each level is a `RANDOlist` entry, by group and
#: position, and the entry by its name in `overrides/tables/randolist.toml`.
#: `TaskProgress(3, 2)` compares the pet bred against `RANDOlist[62]` at the
#: level of the task, and `TaskProgress(3, 1)` the meal against `RANDOlist[63]`.
TARGETS = {(3, 2): "pets_for_task_w4_i_d2", (3, 1): "meals_for_task_w4_i_d0"}

LEADING_NUMBER = re.compile(r"^-?\d+(?:\.\d+)?")


class TaskRepo(Repository[Task]):
    """`TaskDescriptions`, keyed by the task's name.

    Six groups of rows. The group is kept on the row because the section's
    grouping is the only thing that says which set of tasks a row belongs to.
    """

    task_groups = Section(Texts, "TaskDescriptions", grouped=True)
    place = Place("Tasks")

    def build(self) -> None:
        for held in self.task_groups:
            group = held.position
            for position, texts in held.rows.items():
                listing = TARGETS.get((group, position))
                targets = self._targets(listing) if listing is not None else None
                try:
                    entry = self._read(group, position, texts.values, targets)
                except ValueError as error:
                    self.version.problem(
                        f"TaskDescriptions[{group}] row {position}: {error}"
                    )
                    continue
                if entry is None:
                    continue
                self.add(str(entry.name), entry)

    def _targets(self, listing: str) -> list[str] | None:
        """A task's targets per level, or ``None`` with a problem recorded."""
        return listed(self, listing)

    def _read(self, group: int, position: int, row: list[str], targets: list[str] | None) -> Task | None:
        """One row, with the short row reported rather than silently shifted."""
        if len(row) == FULL_WIDTH:
            return Task(
                group=group,
                position=position,
                name=row[NAME],
                description=row[DESCRIPTION],
                level_text=row[LEVEL_TEXT],
                points_base=number_of(row[POINTS_BASE]),
                second_line=row[SECOND_LINE],
                thresholds=_thresholds(row[SECOND_LINE + 1 :]),
                targets=targets,
            )
        if len(row) == FULL_WIDTH - 1:
            # `Achievement_Hunter` has no third column, and the task board reads
            # it by the same positions as every other row: its points from
            # column 3 (`2|0|Filler_lol`, which the game's number conversion
            # takes as 2) and level k's threshold from column 5+k. So its
            # thresholds start at column 5, and the level whose threshold would
            # be column 14 does not exist.
            self.version.problem(
                f"TaskDescriptions[{group}] row {position} ({row[NAME]!r}) is "
                f"{len(row)} wide where every other row is {FULL_WIDTH}; it has "
                f"no third column, and is read by the positions the game reads"
            )
            leading = LEADING_NUMBER.match(row[POINTS_BASE])
            return Task(
                group=group,
                position=position,
                name=row[NAME],
                description=row[DESCRIPTION],
                level_text="",
                points_base=float(leading.group(0)) if leading else 0,
                second_line=row[POINTS_BASE],
                thresholds=_thresholds(row[SECOND_LINE + 1 :]),
                targets=targets,
            )
        self.version.problem(
            f"TaskDescriptions[{group}] row {position} is {len(row)} wide; "
            f"expected {FULL_WIDTH} or {FULL_WIDTH - 1}"
        )
        return None


def _thresholds(texts: list[str]) -> list[float | None]:
    """A task's level thresholds, each as a ``MaybeNumeric`` field reads it."""
    return [maybe_number_of(one) for one in texts]
