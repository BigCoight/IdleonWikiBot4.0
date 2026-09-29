"""MarketInfo."""

from __future__ import annotations

from idleonwikibot.models.world6.farming_market_upgrade import FarmingMarketUpgrade
from idleonwikibot.repos.base import Repository


class FarmingMarketUpgradeRepo(Repository[FarmingMarketUpgrade]):
    sections = ("MarketInfo",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = FarmingMarketUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"MarketInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
