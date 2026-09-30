"""Cooking's kitchens, run from the game's own rules."""

from __future__ import annotations

from idleonwikibot.models.world4.cooking_kitchen import CookingKitchen
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, COST, SPICE = "cooking_rules", "CookingNewKitchenCoinCost", "CookingUpgSpiceCostType"

#: The kitchens the table holds: the wiki's range. The price chain's last arm
#: answers every kitchen past the ones it names.
KITCHENS = range(0, 10)

#: The second input of the spice rule: which upgrade.
SPEED, FIRE, LUCK = 0, 1, 2


class CookingKitchenRepo(Repository[CookingKitchen]):
    """One row per kitchen, keyed by its number.

    The purchase asks the price rule for the cooking screen's ``_GenINFO[62]``.
    **Kitchen 0 has no price**: the chain names kitchens 1 to 8, and its answer
    for 0 is the fallback arm it gives every kitchen it does not name, which
    is not that kitchen's price.
    """

    sections = (FACTS,)
    category = "Worlds/4"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        for kitchen in KITCHENS:
            try:
                cost = rules[COST].run(kitchen, 0) if kitchen else None
                speed, fire, luck = (rules[SPICE].run(kitchen, one) for one in (SPEED, FIRE, LUCK))
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            row = CookingKitchen(
                kitchen=kitchen,
                coin_cost=cost,
                speed_spice=int(speed),
                fire_spice=int(fire),
                luck_spice=int(luck),
            )
            self.add(str(kitchen), row)
