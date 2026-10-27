"""The Orblet Market."""

from __future__ import annotations

from idleonwikibot.models.world_6.exotic_market import OrbletMarketUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class OrbletMarketUpgradeRepo(Repository[OrbletMarketUpgrade]):
    """`OrbletMarket`, keyed by the upgrade's name."""

    sections = ("OrbletMarket",)
    place = Place("Orblet Market")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                upgrade = OrbletMarketUpgrade.from_row(row)
            except ValueError as error:
                self.version.problem(f"OrbletMarket row {index}: {error}")
                continue
            self.add(str(upgrade.name), upgrade)
