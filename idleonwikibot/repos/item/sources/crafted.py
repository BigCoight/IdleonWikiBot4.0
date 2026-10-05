"""Sources that are made: anvil recipes, anvil production and the refinery.

A made item's source is the machine that makes it and nothing else, so each of
these is named by its kind (`SourceNamedBy.Kind`) and carries no reference.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.models.item.item_source import ItemSource

if TYPE_CHECKING:
    from idleonwikibot.repos.item.anvil_production_repo import AnvilProductionRepo
    from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
    from idleonwikibot.repos.item.sources import Found
    from idleonwikibot.repos.world3.refinery_cost_repo import RefineryCostRepo


def recipes(anvil_recipes: AnvilRecipeRepo, found: Found) -> None:
    """Everything the anvil can craft."""
    for recipe in anvil_recipes.as_list:
        found[str(recipe.internal_name)].append(
            ItemSource(
                kind=SourceKind.Recipe,
                named_by=SourceNamedBy.Kind,
                origin="AnvilRecipeRepo",
                quantity=recipe.craft_number,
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
