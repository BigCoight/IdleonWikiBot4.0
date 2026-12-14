"""What marbleizing each Fountain upgrade once more costs in Marbles (`Fount_MarbleizeCost`)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.caverns_shop_cost_rules import (
    CAVERNS_SHOP_COSTS,
)
from idleonwikibot.models.world_5.the_caverns.fountain.fountain_upgrade import (
    FountainMarbleRow,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos._core.declared import Priced, PricedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.fountain.fountain_upgrade_repo import (
    FountainUpgradeRepo,
)


class FountainMarblePriceRepo(PricedRepo):
    """Each upgrade's Marble cost by its marble level, keyed as `FountainUpgradeRepo`."""

    place = Place("The Caverns", "Fountain")
    priced = Priced(CAVERNS_SHOP_COSTS, "Fount_MarbleizeCost", over=FountainUpgradeRepo, args=("group", "index"))


class FountainMarbleCosts(Combined[FountainMarbleRow]):
    """Each Fountain upgrade with its Marble cost by marble level."""

    primary = FountainUpgradeRepo
    joins = (Join(FountainMarblePriceRepo, into="marble_cost"),)
