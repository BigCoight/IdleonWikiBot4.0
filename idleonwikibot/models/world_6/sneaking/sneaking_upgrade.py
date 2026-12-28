"""Ninja knowledge upgrades."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import (
    Count,
    DisplayText,
    MaybeNumeric,
    Numeric,
)


class SneakingUpgrade(BonusCurved, WordsInBonus):
    """One ninja knowledge upgrade.

    Source row, twelve columns. The first four are its box on screen::

        382  45  21  11  Centurion_Lineage  5  Each_Ninja_Knowledge...  2  1.31  0  308  17
    """

    screen_x: Count = column(0)
    screen_y: Count = column(1)
    width: Count = column(2)
    height: Count = column(3)
    name: DisplayText = column(4)
    # 'filler' on the game's unfinished template row.
    bonus_per_level: MaybeNumeric = column(5)
    bonus: DisplayText = column(6)
    cost_base: Numeric = column(7)
    cost_exponent: Numeric = column(8)
    unlock_id: Count = column(9)
    icon_x: Count = column(10)
    icon_y: Count = column(11)

    #: The Coral Reef coral level at which the screen shows the row, or `None`
    #: for a row it always shows -- or where the build's code was not read for
    #: it. The screen shows row ``r`` from a fixed first row onwards only while
    #: the coral's level is above ``r - first_row``.
    coral_level_required: Count | None = None

    #: The row's place in ``NinjaUpg``, counting the unfinished row the
    #: repository leaves out: the screen's own numbering, which prices and
    #: gates are read by.
    position: Count | None = None
    #: The upgrade whose first level opens this one, or `None` for the upgrade
    #: open from the start and for the rows a coral's level opens.
    needs: DisplayText | None = None
    #: The Sneak Mastery rank that gives the row its prerequisite (below it
    #: the row cannot be bought), or `None` for a row no rank gates.
    mastery_rank: Count | None = None

    class Meta:
        width = 12
        match_on = "name"
        hide = ("position", "unlock_id")
        #: ``JadeUpgCost`` with no discount; its factor is by the row's place in ``NinjaUpg``.
        costs = (Cost(
            formula="ifequal({position}, 31, pow(10, 55), ifless(16, {position}, pow(10, floor(2 * ({position} - 15))), "
                    "ifequal({position}, 0, pow(10, 45), 1))) * {cost_base} * pow({cost_exponent}, L)",
            currency="Jade Coin",
        ),)

    def render(self) -> str:
        return self.name

    #: ``level × NinjaUpg[t][5]``.
    level_times: ClassVar[str] = "bonus_per_level"
