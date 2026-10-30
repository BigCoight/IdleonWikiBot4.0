"""The Arcade Shop's levels past its gold balls: the game's rules at each level they treat on their own (a
bonus's value there, with and without the companion the rule doubles it for, and the price of reaching it),
the counter the buy code takes the price from, and the currency that counter holds."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_bonus_rule import ARCADE_BONUS
from idleonwikibot.facts.world_2.arcade.arcade_cost_rule import ARCADE_COST
from idleonwikibot.facts.world_2.arcade.arcade_level_currencies import (
    ARCADE_LEVEL_CURRENCIES,
)
from idleonwikibot.models.overrides.names.arcade_currencies import ArcadeCurrenciesFile
from idleonwikibot.models.world_2.arcade.arcade_level_step import (
    ArcadeLevelCounter,
    ArcadeLevelStep,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.levelled import Tested, TestedRepo
from idleonwikibot.repos._core.override_joins import JoinOverride
from idleonwikibot.repos._core.places import Place

#: The bonus the shared levels are read on: the rules test the level alone, alike for every bonus.
FIRST = bot_parameter(0, why="the bonus row ArcadeBonus's shared level tests run on; they test the level alone, so any row answers alike")
#: The companion the bonus rule doubles a bonus for, owned.
OWNED = bot_parameter(1, why="a page input the bot sets: the companion the rule tests, owned")


class ArcadeLevelBonusRepo(TestedRepo):
    """``ArcadeBonus`` at each level it multiplies on its own, on the first bonus."""

    place = Place("Arcade")
    tested = Tested(ARCADE_BONUS, "ArcadeBonus", arguments=(FIRST,))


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


class ArcadeLevelStepRepo(Combined[ArcadeLevelStep]):
    """Each level ``ArcadeBonus`` names on its own (``101 == ArcadeUpg[e]``), keyed by the level, with the bonus
    there with the companion owned, ``ArcadeCost``'s price of reaching it and its counter's currency. **A level
    one rule names and the other does not, or a counter the currency file does not hold, is a problem**."""

    primary = ArcadeLevelBonusRepo
    joins = (
        Join(Tested(ARCADE_BONUS, "ArcadeBonus", arguments=(FIRST,), page={"companion": OWNED}), drop=("level",),
             rename={"value": "with_companion"}, required=True),
        Join(Tested(ARCADE_COST, "ArcadeCost", arguments=(FIRST,), offset=1), drop=("level",), rename={"value": "price"},
             required=True),
        Join(ArcadeLevelCounterRepo, drop=("level",), required=True),
    )
    overrides = (JoinOverride(ArcadeCurrenciesFile, "currency", by="counter", on="counter", fields=("currency",)),)
