"""OrbletMarketUpgrade: each Orblet Market upgrade with its prices."""

from __future__ import annotations

from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.world_6.exotic_market import (
    OrbletMarketUpgrade as OrbletMarketUpgradeModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_6.orblet_market.orblet_market_price_repo import (
    OrbletMarketPriceRepo,
)
from idleonwikibot.repos.world_6.orblet_market.orblet_market_upgrade_repo import (
    OrbletMarketUpgradeRepo,
)


class OrbletMarketUpgradeRow(OrbletMarketUpgradeModel, WordsInDescription):
    """An Orblet Market upgrade with its prices."""

    position: int | None = None
    prices: list[Numeric] | None = None

    class Meta(OrbletMarketUpgradeModel.Meta):
        #: The prices are the declared cost worked out at each level.
        hide = ("position", "prices")


class OrbletMarketUpgrade(Combined[OrbletMarketUpgradeRow]):
    """Each Orblet Market upgrade with its prices."""

    primary = OrbletMarketUpgradeRepo
    joins = (Join(OrbletMarketPriceRepo, drop=("name",)),)
