"""MarketInfo."""

from __future__ import annotations

from idleonwikibot.models.world_6.farming.farming_market.farming_market_upgrade import (
    FarmingMarketUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class FarmingMarketUpgradeRepo(Repository[FarmingMarketUpgrade]):
    sections = ("MarketInfo",)
    place = Place("Farming", "Farming Market")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = FarmingMarketUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"MarketInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
