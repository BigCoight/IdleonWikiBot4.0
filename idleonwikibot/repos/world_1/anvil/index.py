"""Every repository at Anvil and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.world_1.anvil.anvil_point_cost import (
    AnvilPointCost as AnvilPointCost,
)
from idleonwikibot.models.world_1.anvil.anvil_produce import AnvilProduce as AnvilProduce
from idleonwikibot.models.world_1.anvil.anvil_recipe_source import (
    AnvilRecipeSources as AnvilRecipeSources,
)
from idleonwikibot.models.world_1.anvil.recipe import Recipe as Recipe
from idleonwikibot.repos.world_1.anvil.anvil_point_cost_facts import (
    AnvilPointCostFacts as AnvilPointCostFacts,
)
from idleonwikibot.repos.world_1.anvil.anvil_production_repo import (
    AnvilProductionRepo as AnvilProductionRepo,
)
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import (
    AnvilRecipeRepo as AnvilRecipeRepo,
)
from idleonwikibot.repos.world_1.anvil.anvil_recipe_source_repo import (
    AnvilRecipeSourceRepo as AnvilRecipeSourceRepo,
)
