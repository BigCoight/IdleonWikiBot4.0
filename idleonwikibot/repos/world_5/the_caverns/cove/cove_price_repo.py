"""What each Cove upgrade's next level costs (``Cglunko_upgCost``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules import (
    CAVERNS_SHOP_COSTS,
)
from idleonwikibot.repos._core.declared import Priced, PricedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.cove.cove_upgrade_repo import CoveUpgradeRepo


class CovePriceRepo(PricedRepo):
    """Each upgrade's price by level, keyed as `CoveUpgradeRepo`."""

    place = Place("The Caverns", "Cove")
    priced = Priced(CAVERNS_SHOP_COSTS, "Cglunko_upgCost", over=CoveUpgradeRepo)
