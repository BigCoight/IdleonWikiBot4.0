"""The Arcade Shop's levels past its gold balls, run from the game's own rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.logic.run_rule import exact_levels
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_2.arcade.arcade_bonus_rule import ARCADE_BONUS
from idleonwikibot.facts.world_2.arcade.arcade_cost_rule import ARCADE_COST
from idleonwikibot.facts.world_2.arcade.arcade_level_currencies import (
    ARCADE_LEVEL_CURRENCIES,
)
from idleonwikibot.models.world_2.arcade.arcade_level_step import ArcadeLevelStep
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The terms each rule reads a bonus's level from.
COST_LEVEL, BONUS_LEVEL = "ArcadeUpg[t]", "ArcadeUpg[e]"
#: The bonus the shared levels are read on: they test the level alone.
FIRST = bot_parameter(0, why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class ArcadeLevelStepRepo(Repository[ArcadeLevelStep]):
    """One row per level ``ArcadeBonus`` treats on its own, keyed by the level.

    ``ArcadeBonus`` multiplies a bonus's value at each level it names
    (``101 == ArcadeUpg[e]``); ``ArcadeCost`` names the price of reaching it
    one level below, and the buy code the counter it is taken from. **A level
    one rule names and the other does not is a problem**: the shop's top is the
    highest level ``ArcadeBonus`` names, and the cost rule must price the level
    under each.
    """

    place = Place("Arcade")
    sections = ("ArcadeShopInfo",)

    def build(self) -> None:
        cost, bonus = self.rule(ARCADE_COST, "ArcadeCost"), self.rule(ARCADE_BONUS, "ArcadeBonus")
        currencies = self.fact(ARCADE_LEVEL_CURRENCIES)
        if cost is None or bonus is None or currencies is None:
            return
        reached = sorted(exact_levels(bonus.expression, BONUS_LEVEL))
        priced = {level + 1 for level in exact_levels(cost.expression, COST_LEVEL)}
        if set(reached) != priced:
            self.version.problem(f"{ARCADE_BONUS.name} names levels {reached}, {ARCADE_COST.name} prices {sorted(priced)}")
            return
        info = self.version.section_read_by_rules("ArcadeShopInfo")
        for level in reached:
            currency = currencies.steps.get(str(level - 1))
            if currency is None:
                self.version.problem(f"{ARCADE_LEVEL_CURRENCIES.name} names no counter for level {level - 1}")
                return
            try:
                price = cost.run(FIRST, bindings={"ArcadeUpg": {FIRST: level - 1}})
                multiplier = bonus.run(FIRST, bindings=self._bonus_terms(info, level), with_statements=True)
                owned = bonus.run(FIRST, bindings=self._bonus_terms(info, level, owned=1), with_statements=True)
            except RuleRefused as error:
                self.refused(f"{ARCADE_BONUS.name}", error)
                return
            self.add(str(level), ArcadeLevelStep(level=level, price=price, currency=currency, multiplier=multiplier,
                                                 with_companions=owned))

    @staticmethod
    def _bonus_terms(info: GameValue, level: int, owned: int = 0) -> dict[str, Any]:
        """``ArcadeBonus``'s terms with the bonus's curve at 1: its multiplier alone, with every
        companion it reads owned (``owned=1``) or none."""
        return {
            "DNSM": {"h": {}},
            "CustomLists": {"h": {"ArcadeShopInfo": info}},
            "ArcadeUpg": {FIRST: level},
            "Companions(...)": lambda *_: owned,
            "ArbitraryCode5Inputs(...)": lambda *_: 1,
        }
