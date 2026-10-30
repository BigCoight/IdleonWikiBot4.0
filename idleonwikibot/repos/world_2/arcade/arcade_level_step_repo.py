"""The Arcade Shop's levels past its gold balls: the game's rules at each level they treat on their own,
the counter the buy code takes the price from, and the currency that counter holds."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_level_currencies import (
    ARCADE_LEVEL_CURRENCIES,
)
from idleonwikibot.models.overrides.names.arcade_currencies import ArcadeCurrenciesFile
from idleonwikibot.models.world_2.arcade.arcade_level_step import (
    ArcadeLevelCounter,
    ArcadeLevelStep,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.override_joins import JoinOverride
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_level_rules_repo import (
    ArcadeLevelBonusRepo,
    ArcadeLevelCompanionRepo,
    ArcadeLevelPriceRepo,
)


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
    """Each level ``ArcadeBonus`` names on its own (``101 == ArcadeUpg[e]``), keyed by the level, with
    ``ArcadeCost``'s price of reaching it and its counter's currency. **A level one rule names and the
    other does not, or a counter the currency file does not hold, is a problem**."""

    primary = ArcadeLevelBonusRepo
    joins = (
        Join(ArcadeLevelCompanionRepo, drop=("level",), rename={"value": "with_companion"}, required=True),
        Join(ArcadeLevelPriceRepo, drop=("level",), rename={"value": "price"}, required=True),
        Join(ArcadeLevelCounterRepo, drop=("level",), required=True),
    )
    overrides = (JoinOverride(ArcadeCurrenciesFile, "currency", by="counter", on="counter", fields=("currency",)),)
