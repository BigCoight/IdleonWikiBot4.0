"""GuildBonus."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column, held
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import Count, DisplayText


class GuildBonus(BonusCurved):
    """One GuildBonus row."""

    name: DisplayText = column(0)
    x_pos: Count = column(1)
    y_pos: Count = column(2)
    bonus: DisplayText = column(3)
    #: How the bonus grows with its level: the game's own function and the two
    #: arguments it takes. Gathered rather than spread across three fields,
    #: because what a coefficient means depends on the function beside it --
    #: `x2` is a rate under `add` and an interval under `intervalAdd`.
    scaling: Scaling | None = held(x1=4, x2=5, func=6)
    max_level: Count = column(7)
    req_index: Count = column(8)
    req_level: Count = column(9)
    gp_base_cost: Count = column(10)
    gp_increase: Count = column(11)

    class Meta:
        width = 12
        match_on = "name"
        hide = ("req_index", "x_pos", "y_pos")
        costs = (Cost(
            formula="{gp_base_cost} + {gp_increase} * L", currency="GP", levels="max_level",
        ),)

    def render(self) -> str:
        return str(self.name)

    #: The bonus's scaling.
    scaled_by: ClassVar[str] = "scaling"
