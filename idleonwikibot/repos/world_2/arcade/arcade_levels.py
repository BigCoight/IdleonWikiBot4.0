"""The Arcade Shop's levels past its gold balls: the game's rules at each level they treat on their own (a
bonus's value there, with and without the companion the rule doubles it for, and the price of reaching it),
the counter the buy code takes the price from, and the currency that counter holds."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_bonus_rule import ARCADE_BONUS
from idleonwikibot.facts.world_2.arcade.arcade_cost_rule import ARCADE_COST
from idleonwikibot.facts.world_2.arcade.arcade_level_currencies import (
    ARCADE_LEVEL_CURRENCIES,
)
from idleonwikibot.models._core.currency import Currency
from idleonwikibot.models._core.rule_price import RuleTested
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.overrides.names.arcade_currencies import ArcadeCurrenciesFile
from idleonwikibot.models.world_2.arcade.arcade_level_step import ArcadeLevelCounter
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.levelled import TestedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule

#: The bonus the shared levels are read on: the rules test the level alone, alike for every bonus.
FIRST = bot_parameter(0, why="the bonus row ArcadeBonus's shared level tests run on; they test the level alone, so any row answers alike")
#: A companion the bonus rule reads, owned (`ArcadeCompanionInputRepo` checks it against ``CompanionDB``).
OWNED = bot_parameter(1, why="a page input the bot sets: the companion the rule tests, owned")


class ArcadeLevelStepRepoRow(RuleTested):
    """One level ``ArcadeBonus`` treats on its own: ``value`` is the first bonus there, as the rule gives
    it (its curve times the step's multiplier); ``with_companion`` the same with the companion the rule
    reads owned; ``price`` ``ArcadeCost`` at the level before, paid from ``counter`` in ``currency``."""

    with_companion: Numeric | None = None
    price: Numeric | None = None
    counter: Count | None = None
    currency: Currency | None = None

    def render(self) -> str:
        return f"{self.level}: {self.value} (owned {self.with_companion}), {self.price} from counter {self.counter}"


class ArcadeLevelBonusRepo(TestedRepo):
    """``ArcadeBonus`` at each level it multiplies on its own, on the first bonus."""

    place = Place("Arcade")
    declared = Rule(ARCADE_BONUS, "ArcadeBonus", arguments=(FIRST,), mode=Mode.TESTED)


class ArcadeLevelCounterRepo(Repository[ArcadeLevelCounter]):
    """The buy code's counter for each level past the gold balls, keyed by the level the price reaches."""

    place = Place("Arcade")

    def build(self) -> None:
        currencies = self.fact(ARCADE_LEVEL_CURRENCIES)
        if currencies is None:
            return
        for before, counter in currencies.steps.items():
            level = int(before) + 1
            self.add(str(level), ArcadeLevelCounter(level=level, counter=counter))


class ArcadeLevelStepRepo(Combined[ArcadeLevelStepRepoRow]):
    """Each level ``ArcadeBonus`` names on its own (``101 == ArcadeUpg[e]``), keyed by the level, with the bonus
    there with the companion owned, ``ArcadeCost``'s price of reaching it and its counter's currency. **A level
    one rule names and the other does not, or a counter the currency file does not hold, is a problem**."""

    primary = ArcadeLevelBonusRepo
    place = Place("Arcade", plumbing=True)
    joins = (
        Join(Rule(ARCADE_BONUS, "ArcadeBonus", arguments=(FIRST,), page={"companion": OWNED}, mode=Mode.TESTED), drop=("level",),
             rename={"value": "with_companion"}, required=True),
        Join(Rule(ARCADE_COST, "ArcadeCost", arguments=(FIRST,), offset=1, mode=Mode.TESTED), drop=("level",), rename={"value": "price"},
             required=True),
        Join(ArcadeLevelCounterRepo, drop=("level",), required=True),
        Join(ArcadeCurrenciesFile, table="currency", by="counter", on="counter", take=("currency",)),
    )
