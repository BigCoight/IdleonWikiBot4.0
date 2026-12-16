"""MarketInfo."""

from __future__ import annotations

from idleonwikibot.models.world_6.farming.farming_market.farming_market_upgrade import (
    FarmingMarketUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class FarmingMarketUpgradeRepo(Repository[FarmingMarketUpgrade]):
    rows = Section(FarmingMarketUpgrade, "MarketInfo")
    place = Place("Farming", "Farming Market")
    row_key = "name"
