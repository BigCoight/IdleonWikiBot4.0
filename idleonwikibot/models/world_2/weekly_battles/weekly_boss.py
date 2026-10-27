"""One weekly boss."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class WeeklyBoss(Model):
    """A boss, the three tasks it can set, and its health.

    The task columns hold indices into `WeeklyTASK`, **and the indices are what
    is kept**. Resolving them to whole task models and embedding all three
    publishes a task's text once per boss that can set it; `WeeklyTaskRepo` holds
    the tasks, and one copy is easier to keep right than four.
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
