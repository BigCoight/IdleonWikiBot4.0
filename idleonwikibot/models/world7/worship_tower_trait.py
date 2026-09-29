"""One tower-defence trait."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText


class WorshipTowerTrait(Model):
    """A trait and its upgraded form, each with a number beside it.

    The row pairs two bonuses: a base one and a stronger one, each followed by
    two numbers. What the numbers are is not stated anywhere, so they keep
    neutral names.
    """

    bonus: DisplayText = at(0)
    x1: Count = at(1)
    x2: Count = at(2)
    upgraded_bonus: DisplayText = at(3)
    x3: Count = at(4)
    x4: Count = at(5)

    class Meta:
        width = 6
        match_on = "bonus"

    def render(self) -> str:
        return str(self.bonus)
