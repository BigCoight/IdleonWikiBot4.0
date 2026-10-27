"""One tower-defence trait."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText


class WorshipTowerTrait(Model):
    """A trait and its upgraded form, each with a number beside it.

    The row pairs two bonuses: a base one and a stronger one, each followed by
    two numbers -- how much a pick adds, and which of the tower's stats it adds
    to. Worship's trial code sums them per tower from its trait string.
    """

    bonus: DisplayText = at(0)
    #: What each pick of the trait adds: the tower's stat map gains this per `A` in its
    #: trait string.
    bonus_value: Count = at(1)
    #: Which entry of the tower's stat map `bonus_value` is added to.
    bonus_stat: Count = at(2)
    upgraded_bonus: DisplayText = at(3)
    #: What each pick of the upgraded trait adds, as `bonus_value` is for the base one.
    upgraded_bonus_value: Count = at(4)
    #: Which entry of the tower's stat map `upgraded_bonus_value` is added to.
    upgraded_bonus_stat: Count = at(5)

    class Meta:
        width = 6
        match_on = "bonus"

    def render(self) -> str:
        return str(self.bonus)
