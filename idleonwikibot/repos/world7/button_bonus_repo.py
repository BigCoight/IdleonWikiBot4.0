"""The Button's bonuses, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts.rules import RuleRefused
from idleonwikibot.facts.world7.button_bonuses import BUTTON_BONUSES
from idleonwikibot.facts.world7.table_rules import BUTTON_RULES
from idleonwikibot.models.world7.button_bonus import ButtonBonus
from idleonwikibot.repos.base import Repository

RULES, SCREEN = "button_rules", "button_bonuses"
PER_PRESS = "Button_BonusPerTime"


class ButtonBonusRepo(Repository[ButtonBonus]):
    """One row per bonus the Button's panel names, keyed by its index.

    The panel names nine; the amount is ``Minehead("Button_BonusPerTime")`` run
    for each. A name with no amount is a problem, not a row with a zero.
    """
    category = "Worlds/7"

    def build(self) -> None:
        rules = self.rules(BUTTON_RULES)
        screen = self.fact(BUTTON_BONUSES)
        if rules is None or screen is None:
            return
        for index, label in enumerate(screen.labels):
            try:
                amount = rules[PER_PRESS].run(index, 0)
                row = ButtonBonus(index=index, per_press=amount, label=label)
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{SCREEN} {index}: {error}")
                continue
            self.add(str(index), row)
