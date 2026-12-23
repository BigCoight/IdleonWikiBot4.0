"""What each Ore Muncher food's next level costs (`CostQTY`)."""

from __future__ import annotations

from idleonwikibot.facts.world_7.ore_muncher.ore_munch_rules import ORE_MUNCH_RULES
from idleonwikibot.repos._core.declared import PricedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_1.ore_muncher.ore_munch_food_repo import OreMunchFoodRepo


class OreMunchPriceRepo(PricedRepo):
    """Each food's price by level, keyed as `OreMunchFoodRepo`."""

    place = Place("Ore Muncher")
    declared = Rule(ORE_MUNCH_RULES, "CostQTY", over=OreMunchFoodRepo, mode=Mode.PRICED)
