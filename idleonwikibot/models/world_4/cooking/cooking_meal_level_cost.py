"""The meals it takes to raise a meal one level."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class CookingMealLevelCost(Model):
    """How many of a meal raise it from ``level`` to the next, with no reductions."""

    level: Count
    #: ``CookingR("CookingMenuMealCosts")`` at this level, with the companion,
    #: achievement and dream cloud that reduce it all absent.
    cost: Numeric

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: {self.cost:g}"
