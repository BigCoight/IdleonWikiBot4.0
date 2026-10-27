"""What an arcade bonus costs to raise to its last level paid in balls."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeBonusCost(Model):
    """The gold balls an arcade bonus costs over its gold ball levels."""

    #: The bonus's row in `ArcadeShopInfo`.
    index: Count
    #: ``DungeonCalc("ArcadeCost")`` summed over the gold ball levels, with no Gold
    #: Ball stamp.
    cost_to_max: Numeric
    #: The same with the stamp past the rule's floor on the discount.
    cost_to_max_reduced: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return f"{self.index}: {self.cost_to_max:g} / {self.cost_to_max_reduced:g}"
