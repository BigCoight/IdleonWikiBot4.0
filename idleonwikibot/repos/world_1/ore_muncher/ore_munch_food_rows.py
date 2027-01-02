"""Each Ore Muncher food with its price by level, the rank its bonus needs and the item it is paid in."""

from __future__ import annotations

from idleonwikibot.facts.world_7.ore_muncher.ore_munch_cost_item import (
    ORE_MUNCH_COST_ITEM,
)
from idleonwikibot.facts.world_7.ore_muncher.ore_munch_rules import ORE_MUNCH_RULES
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.rule_price import RULE_NAMED, RulePrice
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.world_1.ore_muncher.ore_munch_food import (
    OreMunchFood,
    OreMunchFoodItem,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.bound_rules import ValuedRepo
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_1.ore_muncher.ore_munch_food_repo import OreMunchFoodRepo
from idleonwikibot.repos.world_1.ore_muncher.ore_munch_price_repo import OreMunchPriceRepo


class OreMunchRankRepo(ValuedRepo):
    """`RankREQ_forBonus(food)`: the Ore Muncher rank a food's bonus needs."""

    place = Place("Ore Muncher")
    declared = Rule(ORE_MUNCH_RULES, "RankREQ_forBonus", over=OreMunchFoodRepo, terms=(("t", "food"),), mode=Mode.VALUED)


class OreMunchCostTypeRepo(ValuedRepo):
    """`CostType(muncher, food)`: the cost type a food's levels are paid in."""

    place = Place("Ore Muncher", plumbing=True)
    declared = Rule(ORE_MUNCH_RULES, "CostType", over=OreMunchFoodRepo, terms=(("t", "muncher"), ("i", "food")), mode=Mode.VALUED)


class OreMunchCostItemRepo(Repository[OreMunchFoodItem]):
    """The item each food's levels are paid in: `ore_munch_cost_item`'s name before the food's cost type."""

    cost_types: OreMunchCostTypeRepo
    place = Place("Ore Muncher")

    def build(self) -> None:
        named = self.fact(ORE_MUNCH_COST_ITEM)
        if named is None:
            return
        for key, one in self.cost_types.items():
            if one.value != int(one.value):
                self.version.problem(f"OreMunch CostType of {key} is {one.value}, not a whole number naming an item")
                continue
            self.add(key, OreMunchFoodItem(item=ItemId(f"{named.prefix}{int(one.value)}")))


class OreMunchFoodsRow(OreMunchFood):
    """A food with its price by level, the rank its bonus needs, and the item it is paid in."""

    cost: RulePrice | None = None
    rank: float | None = None
    cost_item: ItemId | None = None

    class Meta(OreMunchFood.Meta):
        #: ``CostQTY`` with no discount; ``cost`` is the same rule as the page prices it.
        hide = ("muncher", "food", "cost")
        costs = (Cost(formula="{base_cost} * pow({cost_growth}, L)", paid_in="cost_item"),)


class OreMunchFoods(Combined[OreMunchFoodsRow]):
    """Each food with its price, the rank its bonus needs and the item it is paid in."""

    primary = OreMunchFoodRepo
    joins = (
        Join(OreMunchPriceRepo, into="cost"),
        Join(OreMunchRankRepo, drop=RULE_NAMED, rename={"value": "rank"}),
        Join(OreMunchCostItemRepo, rename={"item": "cost_item"}),
    )
