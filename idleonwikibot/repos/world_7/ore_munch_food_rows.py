"""Each Ore Muncher food with its price by level, the rank its bonus needs and the cost type it is paid in."""

from __future__ import annotations

from idleonwikibot.facts.world_7.ore_munch.ore_munch_rules import ORE_MUNCH_RULES
from idleonwikibot.models._core.rule_price import RULE_NAMED
from idleonwikibot.models.world_7.ore_munch_food import OreMunchFoodRow
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.declared import Valued, ValuedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.ore_munch_food_repo import OreMunchFoodRepo
from idleonwikibot.repos.world_7.ore_munch_price_repo import OreMunchPriceRepo


class OreMunchRankRepo(ValuedRepo):
    """`RankREQ_forBonus(food)`: the Ore Muncher rank a food's bonus needs."""

    place = Place("Ore Munch")
    valued = Valued(ORE_MUNCH_RULES, "RankREQ_forBonus", over=OreMunchFoodRepo, terms=(("t", "food"),))


class OreMunchCostTypeRepo(ValuedRepo):
    """`CostType(muncher, food)`: the cost type a food's levels are paid in."""

    place = Place("Ore Munch")
    valued = Valued(ORE_MUNCH_RULES, "CostType", over=OreMunchFoodRepo, terms=(("t", "muncher"), ("i", "food")))


class OreMunchFoods(Combined[OreMunchFoodRow]):
    """Each food with its price, the rank its bonus needs and its cost type."""

    primary = OreMunchFoodRepo
    joins = (
        Join(OreMunchPriceRepo, into="cost"),
        Join(OreMunchRankRepo, drop=RULE_NAMED, rename={"value": "rank"}),
        Join(OreMunchCostTypeRepo, drop=RULE_NAMED, rename={"value": "cost_type"}),
    )
