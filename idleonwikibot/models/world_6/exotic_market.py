"""One Exotic Market upgrade."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ExoticMarketUpgrade(BonusCurved, WordsInBonus):
    """An exotic seed upgrade.

    Six columns beside the Night Market's nine, so a model of its own rather
    than a widened `MarketInfo`. Four of the six have no name anybody has worked
    out; the two that do are the ones the game writes as text.
    """

    name: DisplayText = at(0)
    bonus: DisplayText = at(1)
    #: Which crop the upgrade is paid in, read where the other markets read their cost
    #: type.
    cost_type: Numeric = at(2)
    #: The bonus: `this * level / (1000 + level)` where `diminishing` is set, `this *
    #: level` otherwise.
    bonus_value: Numeric = at(3)
    #: `1` selects the `level / (1000 + level)` form of the bonus.
    diminishing: Numeric = at(4)
    #: Unread: nothing in the game reads column 5, which is `2` in all 80 rows.
    unread_column_5: Count = at(5, asked=True)

    class Meta:
        width = 6
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {self.bonus}"

    #: The level a diminishing bonus is half grown at: the game's ``value * level / (1000 + level)``.
    DIMINISHING_HALF: ClassVar[int] = 1000

    def own_curve(self) -> LevelCurve | None:
        """``bonusValue`` a level, or ``value × level ÷ (1000 + level)`` where it diminishes."""
        return LevelCurve.decayed(self.bonus_value, self.DIMINISHING_HALF) if self.diminishing == 1 else LevelCurve.per_level(self.bonus_value)


class OrbletMarketUpgrade(BonusCurved):
    """One Orblet Market upgrade.

Seven columns, all of them named by the developer's own notes -- whose
    header for this table is **byte-identical to `ZenithMarket`'s**, and two of
    the five fit `ZenithMarket`'s data better than this one's. See the fields.
    """

    name: DisplayText = at(0)
    #: The developer's notes: `Base Cost`.
    base_cost: Numeric = at(1)
    #: The developer's notes: `cost scale 1.N^lv`. Nine of the ten rows are
    #: between 1.08 and 1.5 as that says; one is `50`.
    cost_scaling: Numeric = at(2)
    #: The developer's notes: `Max LV`.
    max_level: Numeric = at(3)
    #: The developer's notes: `Bonus per LV`.
    bonus_per_level: Numeric = at(4)
    #: The developer's notes: `filler`. `1` on nine rows and `4` on one.
    filler: Numeric = at(5)
    description: DisplayText = at(6)

    class Meta:
        width = 7
        match_on = "name"
        #: ``OrbletMarketCost``.
        costs = (
            Cost(formula="floor(L + {base_cost} * pow({cost_scaling}, L))", currency="Orblet", levels="max_level"),
        )

    def render(self) -> str:
        return str(self.name)

    #: The bonus is the level times this.
    level_times: ClassVar[str] = "bonus_per_level"
