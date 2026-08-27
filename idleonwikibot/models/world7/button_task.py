"""One of the Button's tasks."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ButtonTask(Model):
    """A task, and which cycles of the schedule set it.

    `Research[39]` is a hundred-long schedule of task indices. A task can be set
    on several cycles, so the cycles are carried as a list rather than the task
    being repeated once per cycle.
    """

    index: Count
    description: DisplayText = at(0)
    target: Numeric = at(1)
    #: `exponent` and friends -- the game's word for how the target grows.
    scaling: DisplayText = at(2)
    scaling_rate: Numeric = at(3)
    x1: Numeric = at(4)

    #: Which positions of the hundred-cycle schedule set this task.
    cycles: list[Count] = []

    class Meta:
        width = 5
        match_on = "index"

    def render(self) -> str:
        return str(self.description)
