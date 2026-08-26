"""One task, as the task board describes it."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, MaybeNumeric, Numeric


class TaskDescription(Model):
    """A task's name, its text and the thresholds it steps through.

    The row is fifteen columns: five described ones and then a run of numbers
    whose length is whatever is left. **One row of the 116 is fourteen wide** --
    `Achievement_Hunter`, in the first group -- because it is missing the third
    column that every other row carries. 3.0 detected the same row by testing
    whether column 2 was numeric; the width says it more directly, and the
    repository reports it rather than shifting the row's remaining values one
    place to the left.
    """

    name: DisplayText = at(0)
    description: DisplayText = at(1)
    #: `Blank420q` on most rows, and a `|`-separated list of joke nouns on the
    #: rest. 3.0 called it `extraStr` and did not say what it is for.
    x1: DisplayText = at(2)
    x2: Numeric = at(3)
    #: A second line of text, itself `|`-packed. 3.0 called it `descLine2`.
    second_line: DisplayText = at(4)
    #: The thresholds the task steps through, in order. A task with fewer steps
    #: than the row has room for pads the tail with the game's blank `_`, which
    #: becomes `None` -- a threshold that is not there, rather than one of zero.
    thresholds: list[MaybeNumeric] = []

    #: Which of the six groups the row sits in.
    group: Count = 0

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
