"""MarketInfo."""

from __future__ import annotations

from idleonwikibot.models.world_6.farming.farming_market.farming_market_upgrade import (
    FarmingMarketUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class FarmingMarketUpgradeRepo(Repository[FarmingMarketUpgrade]):
    rows = Section(FarmingMarketUpgrade, "MarketInfo")
    place = Place("Farming", "Farming Market")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
