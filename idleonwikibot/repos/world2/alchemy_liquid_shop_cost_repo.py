"""The Alchemy Liquid Shop's prices, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world2.alchemy_liquid_shop_cost import AlchemyLiquidShopCost
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, RULE = "cauldron_cost_rule", "CauldronCosts"

#: The section, the group of it that is the Liquid Shop, and a row's columns:
#: the name, then the liquids it takes from column 5.
SECTION, SHOP, NAME, FIRST_LIQUID, MOST_LIQUIDS = "AlchemyDescription", 5, 0, 5, 4

#: What a row writes where it takes no liquid.
NO_LIQUID = "Blank"

#: The cauldron screen's tab, as the rule reads it: 1 when the Liquid Shop is open.
TAB = 'PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232")._GenINFO[17]'

#: The purchases the table holds: the wiki's longest (Bargain Tag's 19), and
#: one more. The rule has no ceiling.
PURCHASES = range(0, 20)


class AlchemyLiquidShopCostRepo(Repository[AlchemyLiquidShopCost]):
    """``CauldronStats("CauldronCosts", 5, item, liquid)`` per item and purchase, keyed ``item:purchase``.

    The rule's Liquid Shop arm prices a purchase as a base cost grown by the
    purchases already made, ``CauldronInfo[10][item]``.
    """

    sections = (FACTS, SECTION)
    category = "Worlds/2"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        groups = self.section(SECTION)
        if len(groups) <= SHOP:
            self.version.problem(f"{SECTION} has no group {SHOP}, the Liquid Shop")
            return
        custom = {"h": {SECTION: groups}}
        for item, row in enumerate(groups[SHOP]):
            liquids = [
                str(one)
                for one in row[FIRST_LIQUID : FIRST_LIQUID + MOST_LIQUIDS]
                if str(one) != NO_LIQUID
            ]
            for purchase in PURCHASES:
                bindings: dict[str, Any] = {
                    "CustomLists": custom,
                    "CauldronInfo": {10: {item: purchase}},
                    TAB: 1,
                }
                try:
                    costs = [
                        rules[RULE].run(SHOP, item, liquid, bindings=bindings)
                        for liquid in range(len(liquids))
                    ]
                    entry = AlchemyLiquidShopCost(
                        item=item,
                        name=row[NAME],
                        purchase=purchase,
                        liquids=liquids,
                        costs=costs,
                    )
                except RuleRefused as error:
                    self.version.problem(f"{FACT}: {error}")
                    return
                except ValueError as error:
                    self.version.problem(f"{SECTION}[{SHOP}][{item}]: {error}")
                    break
                self.add(f"{item}:{purchase}", entry)
