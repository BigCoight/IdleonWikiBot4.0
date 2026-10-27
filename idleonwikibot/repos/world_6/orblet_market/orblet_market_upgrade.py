"""OrbletMarketUpgrade: each Orblet Market upgrade with its prices."""

from __future__ import annotations

from idleonwikibot.models.world_6.exotic_market import (
    OrbletMarketUpgrade as OrbletMarketUpgradeModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_6.orblet_market.orblet_market_price_repo import (
    OrbletMarketPriceRepo,
)
from idleonwikibot.repos.world_6.orblet_market.orblet_market_upgrade_repo import (
    OrbletMarketUpgradeRepo,
)


class OrbletMarketUpgrade(Combined[OrbletMarketUpgradeModel]):
    """Each Orblet Market upgrade with its prices."""

    primary = OrbletMarketUpgradeRepo
    joins = (Join(OrbletMarketPriceRepo, drop=("name",)),)
