"""The Orblet Market."""

from __future__ import annotations

from idleonwikibot.models.world_6.exotic_market import OrbletMarketUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class OrbletMarketUpgradeRepo(Repository[OrbletMarketUpgrade]):
    """`OrbletMarket`, keyed by the upgrade's name."""

    rows = Section(OrbletMarketUpgrade, "OrbletMarket")
    place = Place("Orblet Market")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
