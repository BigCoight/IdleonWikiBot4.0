"""What each Ore Muncher food's next level costs (`CostQTY`)."""

from __future__ import annotations

from idleonwikibot.facts.world_7.ore_muncher.ore_munch_rules import ORE_MUNCH_RULES
from idleonwikibot.repos._core.declared import Priced, PricedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.ore_muncher.ore_munch_food_repo import OreMunchFoodRepo


class OreMunchPriceRepo(PricedRepo):
    """Each food's price by level, keyed as `OreMunchFoodRepo`."""

    place = Place("Ore Muncher")
    priced = Priced(ORE_MUNCH_RULES, "CostQTY", over=OreMunchFoodRepo)
