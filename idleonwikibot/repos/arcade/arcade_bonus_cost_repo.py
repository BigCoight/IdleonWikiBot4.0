"""Arcade bonus costs, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.models.arcade.arcade_bonus_cost import ArcadeBonusCost
from idleonwikibot.repos.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import GameRule, RuleRefused, game_rules

FACT, RULE = "arcade_cost_rule", "ArcadeCost"

#: The levels paid in gold balls. At level 100 the rule answers a fixed price
#: the arcade takes from ``OptionsListAccount[324]`` instead.
LEVELS = range(0, 100)

#: The Gold Ball stamp's bonus, as the rule reads it, without it and past the
#: floor the rule holds its discount at.
NO_STAMP, FULL_STAMP = 0, 100
STAMP = 'StampBonusOfTypeX("GoldBallz")'


class ArcadeBonusCostRepo(Repository[ArcadeBonusCost]):
    """``DungeonCalc("ArcadeCost", bonus)`` summed per bonus, keyed by the bonus's row.

    The rule reads the bonus's level at ``ArcadeUpg[bonus]`` and rounds each
    level's price, so the sum is of rounded prices.
    """

    sections = (FACTS,)
    category = "Arcade"

    bonuses: ArcadeBonusRepo

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        for index in range(len(self.bonuses.as_list)):
            try:
                full = self._total(rules[RULE], index, NO_STAMP)
                reduced = self._total(rules[RULE], index, FULL_STAMP)
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            row = ArcadeBonusCost(index=index, cost_to_max=full, cost_to_max_reduced=reduced)
            self.add(str(index), row)

    @staticmethod
    def _total(rule: GameRule, index: int, stamp: int) -> float:
        total = 0.0
        for level in LEVELS:
            levels = {index: level}
            total += rule.run(index, bindings={"ArcadeUpg": levels, STAMP: stamp})
        return total
