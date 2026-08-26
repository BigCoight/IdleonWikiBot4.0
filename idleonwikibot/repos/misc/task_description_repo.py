"""The task board's task descriptions."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.task_description import TaskDescription
from idleonwikibot.repos.base import Repository

#: The five columns before the run of thresholds.
NAME, DESCRIPTION, EXTRA, NUMBER, SECOND_LINE = range(5)

#: What every row but one is. The exception is reported, not reshaped.
FULL_WIDTH = 15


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
                x1=row[EXTRA],
                x2=row[NUMBER],
                second_line=row[SECOND_LINE],
                thresholds=list(row[SECOND_LINE + 1 :]),
            )
        if len(row) == FULL_WIDTH - 1:
            # `Achievement_Hunter` has no third column. Reading the row as if it
            # did would put its threshold count in `x1` and its second line in a
            # number field -- plausible-looking values in the wrong places.
            self.version.problem(
                f"TaskDescriptions[{group}] row {position} ({row[NAME]!r}) is "
                f"{len(row)} wide where every other row is {FULL_WIDTH}; it has "
                f"no third column, so that field is left empty"
            )
            return TaskDescription(
                group=group,
                name=row[NAME],
                description=row[DESCRIPTION],
                x1="",
                x2=row[EXTRA],
                second_line=row[NUMBER],
                thresholds=list(row[SECOND_LINE:]),
            )
        self.version.problem(
            f"TaskDescriptions[{group}] row {position} is {len(row)} wide; "
            f"expected {FULL_WIDTH} or {FULL_WIDTH - 1}"
        )
        return None
