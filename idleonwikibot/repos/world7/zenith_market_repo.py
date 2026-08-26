"""ZenithMarket."""

from __future__ import annotations

from idleonwikibot.models.world7.zenith_market import ZenithMarket
from idleonwikibot.repos.base import Repository


class ZenithMarketRepo(Repository[ZenithMarket]):
    sections = ("ZenithMarket",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = ZenithMarket.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ZenithMarket row {index}: {error}")
                continue
            self.add(str(row.name), row)
