"""Every repository at Ore Munch and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RulePrice as RulePrice
from idleonwikibot.models._core.rule_price import RuleValue as RuleValue
from idleonwikibot.models.world_7.ore_munch_food import OreMunchFood as OreMunchFood
from idleonwikibot.models.world_7.ore_munch_food import (
    OreMunchFoodItem as OreMunchFoodItem,
)
from idleonwikibot.models.world_7.ore_munch_food import OreMunchFoodRow as OreMunchFoodRow
from idleonwikibot.repos.world_7.ore_munch_food_repo import (
    OreMunchFoodRepo as OreMunchFoodRepo,
)
from idleonwikibot.repos.world_7.ore_munch_food_rows import (
    OreMunchCostItemRepo as OreMunchCostItemRepo,
)
from idleonwikibot.repos.world_7.ore_munch_food_rows import (
    OreMunchCostTypeRepo as OreMunchCostTypeRepo,
)
from idleonwikibot.repos.world_7.ore_munch_food_rows import OreMunchFoods as OreMunchFoods
from idleonwikibot.repos.world_7.ore_munch_food_rows import (
    OreMunchRankRepo as OreMunchRankRepo,
)
from idleonwikibot.repos.world_7.ore_munch_price_repo import (
    OreMunchPriceRepo as OreMunchPriceRepo,
)
