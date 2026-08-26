"""MarketInfo."""

from __future__ import annotations

from idleonwikibot.models.world6.market_info import MarketInfo
from idleonwikibot.repos.base import Repository


class MarketInfoRepo(Repository[MarketInfo]):
    sections = ("MarketInfo",)
    category = "Worlds/6"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = MarketInfo.from_row(raw)
            except ValueError as error:
                self.version.problem(f"MarketInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
