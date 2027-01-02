"""Summoning upgrades."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class SummoningUpgrade(BonusCurved, WordsInBonus):
    """One node of the summoning upgrade board.

    Source row, twelve columns. The first three place the node on screen::

        427  171  0  White_Essence_Champ  10  1.12  5  0  9999  -1  1  +{%_White_Essence...
    """

    screen_x: Count = column(0)
    screen_y: Count = column(1)
    colour: Count = column(2)
    name: DisplayText = column(3)
    cost: Count = column(4)
    cost_exponent: Numeric = column(5)
    bonus_quantity: Numeric = column(6)
    summon_level_req: Count = column(7)
    max_level: Count = column(8)
    id_req: Count = column(9)
    bonus: DisplayText = column(11)

    #: Whether the board draws the bonus as a discount (``1 - 1/(1 + bonus/100)``),
    #: from the game's code (``facts.world_6.summoning.summoning_discounts``); ``None`` where
    #: the code was not read.
    discount: bool | None = None

    class Meta:
        width = 12
        match_on = "name"
        hide = ("id_req",)
        #: ``UpgCost`` with no discount, in the essence of the upgrade's colour.
        costs = (
            Cost(formula="{cost} * pow({cost_exponent}, L)", levels="max_level"),
        )

    def render(self) -> str:
        return self.name

    #: ``level × SummonUPG[t][6]`` (``Summoning("SummUpgBonus")``).
    level_times: ClassVar[str] = "bonus_quantity"
