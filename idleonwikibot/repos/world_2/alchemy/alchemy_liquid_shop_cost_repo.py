"""The Alchemy Liquid Shop's prices, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_2.alchemy.cauldron_cost_rule import CAULDRON_COSTS
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_2.alchemy.alchemy_liquid_shop_cost import (
    AlchemyLiquidShopCost,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.places import Place

RULE = "CauldronCosts"

#: The section, the group of it that is the Liquid Shop, and a row's columns:
#: the name, then the liquids it takes from column 5.
SECTION, SHOP, NAME, FIRST_LIQUID, MOST_LIQUIDS = "AlchemyDescription", 5, 0, 5, 4

#: What a row writes where it takes no liquid.
NO_LIQUID = "Blank"

#: The cauldron screen's tab, as the rule reads it: 1 when the Liquid Shop is open.
TAB = 'PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232")._GenINFO[17]'

#: The purchases the table holds: the wiki's longest (Bargain Tag's 19), and
#: one more. The rule has no ceiling.
PURCHASES = bot_parameter(range(0, 20), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class AlchemyLiquidShopCostRepo(Repository[AlchemyLiquidShopCost]):
    """``CauldronStats("CauldronCosts", 5, item, liquid)`` per item and purchase, keyed ``item:purchase``.

    The rule's Liquid Shop arm prices a purchase as a base cost grown by the
    purchases already made, ``CauldronInfo[10][item]``.
    """

    descriptions = GroupedSection(Texts, SECTION)
    place = Place("Alchemy")

    def build(self) -> None:
        rules = self.rules(CAULDRON_COSTS)
        if rules is None:
            return
        groups = self.descriptions
        if len(groups) <= SHOP:
            self.version.problem(f"{SECTION} has no group {SHOP}, the Liquid Shop")
            return
        custom = {"h": {SECTION: self.version.section_read_by_rules(SECTION)}}
        for item, held in groups[SHOP].rows.items():
            row = held.values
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
                    self.refused(f"{CAULDRON_COSTS.name}", error)
                    return
                except ValueError as error:
                    self.version.problem(f"{SECTION}[{SHOP}][{item}]: {error}")
                    break
                self.add(f"{item}:{purchase}", entry)
