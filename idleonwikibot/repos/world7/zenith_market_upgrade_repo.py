"""ZenithMarket."""

from __future__ import annotations

from idleonwikibot.models.world7.zenith_market_upgrade import ZenithMarketUpgrade
from idleonwikibot.repos.base import Repository


class ZenithMarketUpgradeRepo(Repository[ZenithMarketUpgrade]):
    sections = ("ZenithMarket",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = ZenithMarketUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ZenithMarket row {index}: {error}")
                continue
            self.add(str(row.name), row)
