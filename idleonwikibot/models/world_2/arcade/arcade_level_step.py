"""A level the Arcade Shop prices past its gold balls."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeLevelStep(Model):
    """One level a bonus reaches past the last level paid in gold balls."""

    #: The level reached.
    level: Count
    #: ``DungeonCalc("ArcadeCost")`` at the level before: the price of reaching it.
    price: Numeric
    #: The ``OptionsListAccount`` counter the price is taken from.
    currency: Count
    #: What ``ArcadeBonus`` multiplies a bonus's value by at this level.
    multiplier: Numeric
    #: The same with every companion the rule reads owned (the Spirit Reindeer's doubling).
    with_companions: Numeric

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: {self.price:g} of [{self.currency}], x{self.multiplier:g} (x{self.with_companions:g})"
