"""Arcade bonus costs, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import exact_levels
from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.world_2.arcade.arcade_cost_rule import ARCADE_COST
from idleonwikibot.models.world_2.arcade.arcade_bonus_cost import ArcadeBonusCost
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo

RULE = "ArcadeCost"

#: The term the rule reads a bonus's level from.
LEVEL = "ArcadeUpg[t]"

#: The Gold Ball stamp's bonus, as the rule reads it, without it and past the
#: floor the rule holds its discount at.
NO_STAMP = bot_parameter(0, why="an argument or range the bot chooses when it runs the game's rule or samples a table")
FULL_STAMP = bot_parameter(100, why="an argument or range the bot chooses when it runs the game's rule or samples a table")
STAMP = 'StampBonusOfTypeX("GoldBallz")'


class ArcadeBonusCostRepo(Repository[ArcadeBonusCost]):
    """``DungeonCalc("ArcadeCost", bonus)`` summed per bonus, keyed by the bonus's row.

    The rule reads the bonus's level at ``ArcadeUpg[bonus]`` and rounds each
    level's price, so the sum is of rounded prices. The levels summed are the
    gold ball levels: those below the first level the rule prices on its own.
    """
    place = Place("Arcade")

    bonuses: ArcadeBonusRepo

    def build(self) -> None:
        rules = self.rules(ARCADE_COST)
        if rules is None:
            return
        steps = exact_levels(rules[RULE].expression, LEVEL)
        if not steps:
            self.version.problem(f"{ARCADE_COST.name}: no level priced on its own, so no last gold ball level")
            return
        levels = range(0, min(steps))
        for index in range(len(self.bonuses.as_list)):
            try:
                full = self._total(rules[RULE], index, NO_STAMP, levels)
                reduced = self._total(rules[RULE], index, FULL_STAMP, levels)
            except RuleRefused as error:
                self.refused(f"{ARCADE_COST.name}", error)
                return
            row = ArcadeBonusCost(index=index, cost_to_max=full, cost_to_max_reduced=reduced)
            self.add(str(index), row)

    @staticmethod
    def _total(rule: GameRule, index: int, stamp: int, levels: range) -> float:
        total = 0.0
        for level in levels:
            held = {index: level}
            total += rule.run(index, bindings={"ArcadeUpg": held, STAMP: stamp})
        return total
