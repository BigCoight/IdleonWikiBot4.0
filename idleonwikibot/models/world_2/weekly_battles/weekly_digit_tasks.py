"""Which Weekly Battles tasks count digits, and the logarithm they count with."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class WeeklyDigitTasks(Model):
    """The tasks whose progress is ``ceil(getLOG(value))``, by their place in `WeeklyTASK`.

    ``getLOG(x)`` is ``ln(max(x, 1)) / log_divisor``. The divisor is a little
    above ln 10, so a count of exactly ``10^(d-1)`` reads ``d - 1`` digits and
    the task's ``d`` digits start one above it.
    """

    tasks: list[Count]
    log_divisor: Numeric

    def digits(self, value: float) -> int:
        """The digits the game counts for ``value``."""
        return math.ceil(math.log(max(value, 1)) / self.log_divisor)

    def least(self, digits: int) -> int:
        """The smallest whole value the game counts as ``digits`` digits."""
        value = max(1, math.floor(math.exp(self.log_divisor * (digits - 1))))
        while self.digits(value) < digits:
            value += 1
        return value

    def render(self) -> str:
        return ", ".join(str(one) for one in self.tasks)
