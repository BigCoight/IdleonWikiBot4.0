"""The Exotic Market."""

from __future__ import annotations

from idleonwikibot.models.world_6.exotic_market import ExoticMarketUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class ExoticMarketUpgradeRepo(Repository[ExoticMarketUpgrade]):
    """`MarketExoticInfo`, keyed by the upgrade's name.

    Beside the Night Market, which was already ported. Nothing had read this
    one; it was found by sweeping the tables no repository declares.
    """

    sections = ("MarketExoticInfo",)
    place = Place("Farming", "Exotic Market")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                upgrade = ExoticMarketUpgrade.from_row(row)
            except ValueError as error:
                self.version.problem(f"MarketExoticInfo row {index}: {error}")
                continue
            self.add(str(upgrade.name), upgrade)
