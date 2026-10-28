"""What each Fountain upgrade's next level costs (``Cost_FountainUPG``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules import (
    CAVERNS_SHOP_COSTS,
)
from idleonwikibot.repos._core.declared import Priced, PricedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    FountainUpgradeRepo,
)


class FountainPriceRepo(PricedRepo):
    """Each upgrade's price by level, keyed as `FountainUpgradeRepo`."""

    place = Place("The Caverns", "Fountain")
    priced = Priced(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", over=FountainUpgradeRepo)
