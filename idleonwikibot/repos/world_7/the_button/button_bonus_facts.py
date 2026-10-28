"""The Button's bonuses, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_7.the_button.button_bonuses import BUTTON_BONUSES
from idleonwikibot.facts.world_7.the_button.button_rules import BUTTON_RULES
from idleonwikibot.models.world_7.the_button.button_bonus import ButtonBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

PER_PRESS = "Button_BonusPerTime"


class ButtonBonusFacts(Repository[ButtonBonus]):
    """One row per bonus the Button's panel names, keyed by its index.

    The panel names nine; the amount is ``Minehead("Button_BonusPerTime")`` run
    for each. A name with no amount is a problem, not a row with a zero.
    """
    place = Place("The Button")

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
                self.refused(f"{BUTTON_BONUSES.name} {index}", error)
                continue
            self.add(str(index), row)
