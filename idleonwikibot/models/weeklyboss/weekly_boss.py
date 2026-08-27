"""One weekly boss."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class WeeklyBoss(Model):
    """A boss, the three tasks it can set, and its health.

    The task columns hold indices into `WeeklyTASK`. 3.0 resolved them to whole
    task models and embedded all three, so a task's text was published once per
    boss that could set it. The indices are kept here: `WeeklyTaskRepo` holds the
    tasks, and one copy of a task is easier to keep right than four.
    """

    name: DisplayText = at(0)
    #: Positions in `WeeklyTASK` -- the three tasks this boss draws from.
    task_indices: list[Count] = []
    health: Count = at(4)
    health_multiplier: Numeric = at(5)
    x: Count = at(6)
    y: Count = at(7)
    x_offset: Count = at(8)

    class Meta:
        width = 9
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
