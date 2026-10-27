"""Sources that are made: anvil recipes, anvil production, the refinery, the
forge and obol combining.

A made item's source is the machine that makes it, so the machines are named by
their kind (`SourceNamedBy.Kind`); a forge bar is referenced by its ore and a
combined obol by the obol it was combined from.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.items.item_source import ItemSource

if TYPE_CHECKING:
    from idleonwikibot.repos.items.sources import Found, Namer
    from idleonwikibot.repos.world_1.anvil.anvil_production_repo import (
        AnvilProductionRepo,
    )
    from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
    from idleonwikibot.repos.world_1.forge.forge_material_repo import ForgeOreRepo
    from idleonwikibot.repos.world_2.obols.obol_rarity_repo import ObolRarityRepo
    from idleonwikibot.repos.world_2.obols.obol_rule_repo import ObolRuleRepo
    from idleonwikibot.repos.world_3.construction.refinery_cost_repo import (
        RefineryCostRepo,
    )


def recipes(anvil_recipes: AnvilRecipeRepo, found: Found) -> None:
    """Everything the anvil can craft.

    The reference is the recipe's place on the anvil, ``<tab>:<position>``, both
    from 1 as the game lays them out; never the item it makes, which the reader is
    already looking at. A craft makes one, so no quantity is given.
    """
    for recipe in anvil_recipes.as_list:
        found[str(recipe.internal_name)].append(
            ItemSource(
                kind=SourceKind.Recipe,
                named_by=SourceNamedBy.Kind,
                origin="AnvilRecipeRepo",
                reference=f"{int(recipe.tab)}:{int(recipe.craft_number)}",
            )
        )


def anvil_production(production: AnvilProductionRepo, found: Found) -> None:
    """Everything the anvil produces over time."""
    for produce in production.as_list:
        found[str(produce.item)].append(
            ItemSource(
                kind=SourceKind.AnvilProduce,
                named_by=SourceNamedBy.Kind,
                origin="AnvilProductionRepo",
            )
        )


def refinery(salts: RefineryCostRepo, found: Found) -> None:
    """Every salt the refinery makes.

    The row is keyed by what comes out; ``cost`` is what goes in, and belongs
    to `ItemUsageRepo` rather than here.
    """
    for salt in salts.as_list:
        found[str(salt.name)].append(
            ItemSource(
                kind=SourceKind.Refinery,
                named_by=SourceNamedBy.Kind,
                origin="RefineryCostRepo",
            )
        )


def forge(ores: ForgeOreRepo, found: Found) -> None:
    """Every bar the forge smelts, referenced by its ore.

    `ForgeOreRepo` holds each ore the forge takes and the bar it makes; how
    many ores a bar takes is a cost, which belongs to `ItemUsageRepo`.
    """
    for ore in ores.as_list:
        found[str(ore.bar)].append(
            ItemSource(
                kind=SourceKind.Forge,
                reference=str(ore.item),
                named_by=SourceNamedBy.Kind,
                origin="ForgeOreRepo",
            )
        )


def obol_combining(
    rules: ObolRuleRepo, rarities: ObolRarityRepo, item: Namer, found: Found
) -> None:
    """Every obol made by combining two of the tier below, at the odds of one try.

    A successful combine replaces the obol's rarity in its id with the next
    rarity (``ObolRarities[ID]`` with ``ObolRarities[ID + 1]``), and succeeds on
    `combine_chance` of tries. An obol whose id does not carry its rarity, or
    whose next one is no item, combines into nothing here. Named by the obol
    combined.
    """
    names = [str(one.name) for one in sorted(rarities.as_list, key=lambda one: int(one.index))]
    for rule in rules.as_list:
        tier = int(rule.tier)
        if tier + 1 >= len(names) or names[tier] not in str(rule.item):
            continue
        made = str(rule.item).replace(names[tier], names[tier + 1])
        if made == str(rule.item) or not item(made)[0]:
            continue
        name, named_by = item(str(rule.item))
        found[made].append(
            ItemSource(
                kind=SourceKind.ObolCombining,
                reference=str(rule.item),
                name=name,
                named_by=named_by,
                origin="ObolRuleRepo",
                chance=float(rule.combine_chance),
            )
        )
