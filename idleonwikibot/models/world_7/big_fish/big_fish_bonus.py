"""Big Fish bonuses."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import DisplayText, Numeric


class BigFishBonus(BonusCurved, WordsInDescription):
    """One Big Fish bonus.

    These do not live in a section of their own. They are entry 18 of the ragged
    ``Spelunky`` array, and each entry is one comma-separated string rather than
    an already-split row::

        Advice_on_Life_and_Death,Well_uhh_dying_is_bad._@_+{%_faster_W7_mob_respawn_rate,10,26,filler
    """

    name: DisplayText = column(0)
    description: DisplayText = column(1)
    #: The bonus approaches this: `level / (100 + level) * this`.
    max_bonus: Numeric = column(2)
    #: `BigFishCost = 1.15 ** level * 10.01 ** this`.
    cost_exponent: Numeric = column(3)

    class Meta:
        width = 5
        match_on = "name"
        #: ``BigFishCost``.
        costs = (
            Cost(formula="pow(10.01, {cost_exponent}) * pow(1.15, L)"),
        )

    def render(self) -> str:
        return self.name

    #: The level a piece of advice gives half its max at (``100 + level``).
    HALF: ClassVar[int] = 100

    def own_curve(self) -> LevelCurve | None:
        """``max × level ÷ (100 + level)`` (``Spelunk("BigFishBonuses")``)."""
        return LevelCurve.decayed(self.max_bonus, self.HALF)
