"""A task row keeps its group and its place in the group: `Tasks[1][group][position]`
is the task's level, so a stat reading it finds the row by both."""

from __future__ import annotations

from typing import Protocol

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.tasks.task_repo import TaskRepo


#: A full-width row: five described columns, then ten thresholds.
class MakesBuild(Protocol):
    """``tmp_build``: a throwaway build of the sections given."""

    def __call__(self, **sections: list[list[list[str]]]) -> Version: ...


ROW: list[str] = ["Name", "Desc", "extra", "5", "line2"] + [str(n) for n in range(10)]


def test_a_row_keeps_its_group_and_place_in_it(tmp_build: MakesBuild) -> None:
    groups: list[list[list[str]]] = [[ROW], [["Other", *ROW[1:]], ["Third", *ROW[1:]]]]
    third = TaskRepo.load(tmp_build(TaskDescriptions=groups)).require("Third")
    assert (third.group, third.position) == (1, 1)
