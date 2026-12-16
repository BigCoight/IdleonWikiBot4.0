"""Every repository at Ore Muncher and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RulePrice as RulePrice
from idleonwikibot.models._core.rule_price import RuleStep as RuleStep
from idleonwikibot.models._core.rule_price import RuleValue as RuleValue
from idleonwikibot.models.world_7.ore_munch_food import OreMunchFood as OreMunchFood
from idleonwikibot.models.world_7.ore_munch_food import (
    OreMunchFoodItem as OreMunchFoodItem,
)
from idleonwikibot.models.world_7.ore_muncher import OreMuncher as OreMuncher
from idleonwikibot.models.world_7.ore_muncher import (
    OreMuncherExpFormula as OreMuncherExpFormula,
)
from idleonwikibot.models.world_7.ore_muncher import OreMuncherName as OreMuncherName
from idleonwikibot.models.world_7.ore_muncher import OreMuncherNamed as OreMuncherNamed
from idleonwikibot.repos.world_7.ore_muncher.ore_munch_food_repo import (
    OreMunchFoodRepo as OreMunchFoodRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_munch_food_rows import (
    OreMunchCostItemRepo as OreMunchCostItemRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_munch_food_rows import (
    OreMunchCostTypeRepo as OreMunchCostTypeRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_munch_food_rows import (
    OreMunchFoods as OreMunchFoods,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_munch_food_rows import (
    OreMunchRankRepo as OreMunchRankRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_munch_price_repo import (
    OreMunchPriceRepo as OreMunchPriceRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_muncher_repos import (
    OreMuncherExpCalculatorRepo as OreMuncherExpCalculatorRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_muncher_repos import (
    OreMuncherExpRepo as OreMuncherExpRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_muncher_repos import (
    OreMuncherFirstRepo as OreMuncherFirstRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_muncher_repos import (
    OreMuncherListRepo as OreMuncherListRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_muncher_repos import (
    OreMuncherNameRepo as OreMuncherNameRepo,
)
from idleonwikibot.repos.world_7.ore_muncher.ore_muncher_repos import (
    OreMuncherRepo as OreMuncherRepo,
)
