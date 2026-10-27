"""Cooking's kitchens, run from the game's own rules."""

from __future__ import annotations

from idleonwikibot.facts.rules import RuleRefused
from idleonwikibot.facts.world7.table_rules import COOKING_RULES
from idleonwikibot.models.world_4.cooking.cooking_kitchen import CookingKitchen
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

COST, SPICE = "CookingNewKitchenCoinCost", "CookingUpgSpiceCostType"

#: The kitchens the table holds: the wiki's range. The price chain's last arm
#: answers every kitchen past the ones it names.
KITCHENS = range(0, 10)

#: The second input of the spice rule: which upgrade.
SPEED, FIRE, LUCK = 0, 1, 2


class CookingKitchenFacts(Repository[CookingKitchen]):
    """One row per kitchen, keyed by its number.

    The purchase asks the price rule for the cooking screen's ``_GenINFO[62]``.
    **Kitchen 0 has no price**: the chain names kitchens 1 to 8, and its answer
    for 0 is the fallback arm it gives every kitchen it does not name, which
    is not that kitchen's price.
    """
    place = Place("Cooking")

    def build(self) -> None:
        rules = self.rules(COOKING_RULES)
        if rules is None:
            return
        for kitchen in KITCHENS:
            try:
                cost = rules[COST].run(kitchen, 0) if kitchen else None
                speed, fire, luck = (rules[SPICE].run(kitchen, one) for one in (SPEED, FIRE, LUCK))
            except RuleRefused as error:
                self.refused(f"{COOKING_RULES.name}", error)
                return
            row = CookingKitchen(
                kitchen=kitchen,
                coin_cost=cost,
                speed_spice=int(speed),
                fire_spice=int(fire),
                luck_spice=int(luck),
            )
            self.add(str(kitchen), row)
