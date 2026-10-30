"""A level the Arcade Shop treats on its own past its gold balls, and the counter its price is taken from."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models._core.rule_price import RuleTested
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeLevelCounter(Model):
    """The ``OptionsListAccount`` counter the buy code takes a level's price from."""

    #: The level the price reaches (the buy code names the level before it).
    level: Count
    counter: Count

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: counter {self.counter}"


class ArcadeLevelStep(RuleTested):
    """One level ``ArcadeBonus`` treats on its own: ``value`` is the first bonus there, as the rule gives
    it (its curve times the step's multiplier); ``with_companion`` the same with the companion the rule
    reads owned; ``price`` ``ArcadeCost`` at the level before, paid from ``counter`` in ``currency``."""

    with_companion: Numeric | None = None
    price: Numeric | None = None
    counter: Count | None = None
    currency: Currency | None = None

    def render(self) -> str:
        return f"{self.level}: {self.value} (owned {self.with_companion}), {self.price} from counter {self.counter}"
