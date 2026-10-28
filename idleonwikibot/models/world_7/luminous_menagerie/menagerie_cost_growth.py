"""How fast each Menagerie boost's cost grows a level."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class MenagerieCostGrowthGroup(Model):
    """The boosts, by place from 0, whose cost grows by ``growth`` a level."""

    boosts: list[int]
    growth: Numeric


class MenagerieCostGrowth(Model):
    """``MenagerieStuff("CostExponent", 0, i)`` (``facts.world_7.luminous_menagerie.menagerie_cost_growth``).

    A boost in one of ``groups`` grows by that group's ``growth`` a level,
    any other by ``otherwise``: its next level costs ``growth ** level`` times
    its base, among the other terms of ``MenagerieStuff("Cost", 2, i)``.
    """

    class Meta:
        whole = True

    groups: list[MenagerieCostGrowthGroup]
    otherwise: Numeric

    def growth(self, boost: int) -> float:
        """The growth a level of the boost at place ``boost``, from 0."""
        return next((float(one.growth) for one in self.groups if boost in one.boosts), float(self.otherwise))

    def render(self) -> str:
        return ", ".join(f"{one.boosts}: {one.growth}" for one in self.groups) + f", others: {self.otherwise}"
