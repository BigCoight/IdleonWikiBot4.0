"""Upgrade."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class SpelunkingUpgrade(BonusCurved, WordsInDescription):
    """One row of the game's SpelunkUpg data.

    ``column`` and ``tier`` are where the shop draws the upgrade, and together
    they are what it costs. ``ShopUpgCost`` multiplies :attr:`cost_base` by
    ``9.5 ** column`` and ``6.3 ** tier``, so a shop laid out differently is a
    shop priced differently.

    ``unlocked_by`` is a **position in this same table**, not a count.
    ``ShopUpgVisible`` reads ``save.Spelunk[5][SpelunkUpg[t][6]]``, so it is the
    upgrade that has to be owned before this one is on offer. The first upgrade
    is visible unconditionally and its field says nothing.

    **The tier is read, not counted.** It is not the order the rows are stored
    in: column 4 holds upgrades 12, 13 and 14 and draws them 12, 14, 13. Reading
    it reproduces every unlock price the wiki's hand-written table printed, all
    forty-three, exactly; counting the rows misses two of them.
    """

    name: DisplayText = at(0)
    cost_base: Numeric = at(1)
    cost_increment: Numeric = at(2)
    max_level: Count = at(3)
    bonus_per_level: Count = at(4)
    #: Unread: nothing in the game reads column 5, which is `1` in all 68 rows.
    unread_column_5: Count = at(5, asked=True)
    unlocked_by: Count = at(6)
    column: Count = at(7)
    tier: Count = at(8)
    #: `1` where the maximum level is used as written, otherwise it is rounded; every
    #: maximum is already whole, so it changes nothing today.
    max_level_unrounded: Count = at(9, asked=True)
    dash1: DisplayText = at(10)
    dash2: DisplayText = at(11)
    description: DisplayText = at(12)
    dash3: DisplayText = at(13)

    class Meta:
        width = 14
        match_on = "name"
        #: Where in the upgrade grid this sits. Both are drawn positions
        #: rather than bonuses, and both set the price.
        hide = ("column", "tier")
        costs = (Cost(
            formula="0.25 * {cost_base} * pow(9.5, {column}) * pow(6.3, {tier}) * ifless({place}, 52, 1, 10000000) "
                    "* ifless({place}, 66, 1, 1000000000) * (10 + L) * pow({cost_increment}, L) + pow(L, 2) + 5 * L",
            currency="Amber", levels="max_level",
        ),)

    def render(self) -> str:
        return str(self.name)

    #: ``SpelunkUpg[t][4] × level`` (``Spelunk("ShopUpgBonus")``).
    level_times: ClassVar[str] = "bonus_per_level"
