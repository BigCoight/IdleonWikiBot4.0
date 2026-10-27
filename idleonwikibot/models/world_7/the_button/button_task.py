"""One of the Button's tasks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.columns import held
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ButtonTask(Model):
    """A task, and which cycles of the schedule set it.

    `Research[39]` is a hundred-long schedule of task indices. A task can be set
    on several cycles, so the cycles are carried as a list rather than the task
    being repeated once per cycle.

    **The target and its two arguments are one thing.** They were `target`,
    `scaling` and `scaling_rate` -- a base, a function name and a coefficient,
    which is what every other curve in the game is -- and they were kept apart
    because `exponent`, `linear` and `step` were three words no branch of
    `ArbitraryCode5Inputs` answered to, so nothing could evaluate them. The
    developer's own notes write all three out as formulas, `models.formula`
    knows them now, and the three columns are a `Scaling` like any other.

    **Its argument is total button clicks, not a level.** `scaling.at(40)` is
    the target after forty clicks.
    """

    index: Count
    description: DisplayText = at(0)
    #: The developer's notes: `base Req(B)`, `scaling type` and `Scaling Val (N)`,
    #: which are the base, the function and its coefficient.
    scaling: Scaling | None = held(x1=1, func=2, x2=3)
    #: The developer's notes: `Filler`. **The values disagree**: `0` on 35 of
    #: the 57 rows and `1` on the other 22, which is a flag rather than a
    #: column nobody fills. Named on their word, with the measurement kept
    #: beside it.
    filler: Numeric = at(4)

    #: Which positions of the hundred-cycle schedule set this task.
    cycles: list[Count] = []

    class Meta:
        width = 5
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)
