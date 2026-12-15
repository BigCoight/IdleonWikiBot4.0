"""One task, as the task board describes it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import (
    Count,
    DisplayText,
    MaybeNumeric,
    Numeric,
    spaced,
)


class Task(Model):
    """A task's name, its text and the thresholds it steps through.

    The row is fifteen columns: five described ones and then a run of numbers
    whose length is whatever is left. **One row of the 116 is fourteen wide** --
    `Achievement_Hunter`, in the first group -- because it is missing the third
    column that every other row carries. **Detected by width**, which says it
    directly where testing whether column 2 is numeric says it by proxy, and the
    repository reports it rather than shifting the row's remaining values one
    place to the left.
    """

    name: DisplayText = at(0)
    description: DisplayText = at(1)
    #: `|`-separated words, one per level, written where the description has `}`.
    #: `Blank420q` is none.
    level_text: DisplayText = at(2)
    #: Completing the task adds `floor(this + (world + 1) * level)` to the account's
    #: task points (`Tasks[4][0]`).
    points_base: Numeric = at(3)
    #: A second line of text, itself `|`-packed.
    second_line: DisplayText = at(4)
    #: The thresholds the task steps through, in order. A task with fewer steps
    #: than the row has room for pads the tail with the game's blank `_`, which
    #: becomes `None` -- a threshold that is not there, rather than one of zero.
    thresholds: list[MaybeNumeric] = []

    #: Which of the six groups the row sits in.
    group: Count = 0
    #: The row's place in its group: `Tasks[1][group][position]` is the task's level.
    position: Count = 0
    #: What the task asks for at each of its levels, where the game keeps that
    #: in a list rather than the text: World 4's pet and meal tasks read their
    #: `RANDOlist` entry at the task's level. `None` for every other task.
    targets: list[str] | None = None

    class Meta:
        hide = ("position",)
        match_on = "name"

    @property
    def shown_description(self) -> str:
        """The description as the board writes it, its edge spaces kept."""
        return spaced(self.description)

    def render(self) -> str:
        return str(self.name)
