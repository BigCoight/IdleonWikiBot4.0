"""ZenithMarket."""

from __future__ import annotations

from idleonwikibot.models.world_7.zenith_market.zenith_market_upgrade import (
    ZenithMarketUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class ZenithMarketUpgradeRepo(Repository[ZenithMarketUpgrade]):
    sections = ("ZenithMarket",)
    place = Place("Zenith Market")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = ZenithMarketUpgrade.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ZenithMarket row {index}: {error}")
                continue
            self.add(str(row.name), row)
