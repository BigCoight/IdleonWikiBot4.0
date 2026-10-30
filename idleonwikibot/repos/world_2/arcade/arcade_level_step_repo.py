"""The Arcade Shop's levels past its gold balls, from the game's own rules at those levels."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_level_currencies import (
    ARCADE_LEVEL_CURRENCIES,
)
from idleonwikibot.models.world_2.arcade.arcade_level_step import ArcadeLevelStep
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.world_2.arcade.arcade_level_rules_repo import (
    FIRST,
    ArcadeLevelBonusRepo,
    ArcadeLevelCompanionRepo,
    ArcadeLevelPriceRepo,
)


class ArcadeLevelStepRepo(Repository[ArcadeLevelStep]):
    """One row per level ``ArcadeBonus`` treats on its own, keyed by the level.

    ``ArcadeBonus`` multiplies a bonus's value at each level it names (``101 == ArcadeUpg[e]``);
    the multiplier is its value there over the bonus's own curve at that level. ``ArcadeCost``
    names the price of reaching it one level below, and the buy code the counter it is taken from.
    **A level one rule names and the other does not is a problem**: the shop's top is the highest
    level ``ArcadeBonus`` names, and the cost rule must price the level under each.
    """

    place = Place("Arcade")

    bonuses: ArcadeBonusRepo
    prices: ArcadeLevelPriceRepo
    values: ArcadeLevelBonusRepo
    owned: ArcadeLevelCompanionRepo

    def build(self) -> None:
        currencies = self.fact(ARCADE_LEVEL_CURRENCIES)
        first = self.bonuses.as_list[FIRST] if len(self.bonuses.as_list) > FIRST else None
        if currencies is None or first is None or first.scaling is None:
            return
        reached, priced = dict(self.values.items()), dict(self.prices.items())
        if set(reached) != set(priced):
            self.version.problem(f"ArcadeBonus names levels {sorted(reached)}, ArcadeCost prices {sorted(priced)}")
            return
        companions = dict(self.owned.items())
        levels = {key: one.level for key, one in reached.items()}
        for key in sorted(levels, key=levels.__getitem__):
            value = reached[key]
            currency = currencies.steps.get(str(value.level - 1))
            if currency is None:
                self.version.problem(f"{ARCADE_LEVEL_CURRENCIES.name} names no counter for level {value.level - 1}")
                return
            curve = first.scaling.at(value.level)
            if not curve:
                self.version.problem(f"ArcadeShopInfo's first curve is 0 at level {value.level}: no multiplier to read")
                return
            self.add(key, ArcadeLevelStep(level=value.level, price=priced[key].value, currency=currency,
                                          multiplier=value.value / curve, with_companions=companions[key].value / curve))
