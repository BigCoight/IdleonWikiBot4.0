"""The Button's bonuses, from the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.button_bonus import ButtonBonus
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

RULES, SCREEN = "button_rules", "button_bonuses"
PER_PRESS = "Button_BonusPerTime"


class ButtonBonusRepo(Repository[ButtonBonus]):
    """One row per bonus the Button's panel names, keyed by its index.

    The panel names nine; the amount is ``Minehead("Button_BonusPerTime")`` run
    for each. A name with no amount is a problem, not a row with a zero.
    """

    sections = (FACTS,)
    category = "Worlds/7"

    def build(self) -> None:
        rules = game_rules(self, RULES)
        screen = code_fact(self, SCREEN)
        if rules is None or screen is None:
            return
        for index, label in enumerate(screen["labels"]):
            try:
                amount = rules[PER_PRESS].run(index, 0)
                row = ButtonBonus(index=index, per_press=amount, label=label)
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{SCREEN} {index}: {error}")
                continue
            self.add(str(index), row)
