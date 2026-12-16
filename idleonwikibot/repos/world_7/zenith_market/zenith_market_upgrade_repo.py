"""ZenithMarket."""

from __future__ import annotations

from idleonwikibot.models.world_7.zenith_market.zenith_market_upgrade import (
    ZenithMarketUpgrade,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class ZenithMarketUpgradeRepo(Repository[ZenithMarketUpgrade]):
    rows = Section(ZenithMarketUpgrade, "ZenithMarket")
    place = Place("Zenith Market")
    row_key = "name"
