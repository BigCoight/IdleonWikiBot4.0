"""The task board's task descriptions."""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.models.misc.task_description import TaskDescription
from idleonwikibot.repos.base import Repository

#: The five columns before the run of thresholds.
NAME, DESCRIPTION, TIER_WORDS, FIRST_TIER_POINTS, SECOND_LINE = range(5)

#: What every row but one is. The exception is reported, and read as the game
#: reads it.
FULL_WIDTH = 15

#: The leading number of a text, as the game's number conversion takes it
#: (``2|0|Filler_lol`` is 2).
LEADING_NUMBER = re.compile(r"^-?\d+(?:\.\d+)?")


class TaskDescriptionRepo(Repository[TaskDescription]):
    """`TaskDescriptions`, keyed by the task's name.

    Six groups of rows. The group is kept on the row because the section's
    grouping is the only thing that says which set of tasks a row belongs to.
    """

    sections = ("TaskDescriptions",)
    category = "Misc"

    def build(self) -> None:
        for group, rows in enumerate(self.section()):
            for position, row in enumerate(rows):
                try:
                    entry = self._read(group, position, row)
                except ValueError as error:
                    self.version.problem(
                        f"TaskDescriptions[{group}] row {position}: {error}"
                    )
                    continue
                if entry is not None:
                    self.add(str(entry.name), entry)

    def _read(self, group: int, position: int, row: Any) -> TaskDescription | None:
        """One row, with the short row reported rather than silently shifted."""
        if len(row) == FULL_WIDTH:
            return TaskDescription(
                group=group,
                name=row[NAME],
                description=row[DESCRIPTION],
                tier_words=row[TIER_WORDS],
                first_tier_points=row[FIRST_TIER_POINTS],
                second_line=row[SECOND_LINE],
                thresholds=list(row[SECOND_LINE + 1 :]),
            )
        if len(row) == FULL_WIDTH - 1:
            # `Achievement_Hunter` has no third column, and the task board reads
            # it by the same positions as every other row: its points from
            # column 3 (`2|0|Filler_lol`, which the game's number conversion
            # takes as 2) and tier k's threshold from column 5+k. So its
            # thresholds start at column 5, and the tier whose threshold would
            # be column 14 does not exist.
            self.version.problem(
                f"TaskDescriptions[{group}] row {position} ({row[NAME]!r}) is "
                f"{len(row)} wide where every other row is {FULL_WIDTH}; it has "
                f"no third column, and is read by the positions the game reads"
            )
            leading = LEADING_NUMBER.match(str(row[FIRST_TIER_POINTS]))
            return TaskDescription(
                group=group,
                name=row[NAME],
                description=row[DESCRIPTION],
                tier_words="",
                first_tier_points=float(leading.group(0)) if leading else 0,
                second_line=row[FIRST_TIER_POINTS],
                thresholds=list(row[SECOND_LINE + 1 :]),
            )
        self.version.problem(
            f"TaskDescriptions[{group}] row {position} is {len(row)} wide; "
            f"expected {FULL_WIDTH} or {FULL_WIDTH - 1}"
        )
        return None
