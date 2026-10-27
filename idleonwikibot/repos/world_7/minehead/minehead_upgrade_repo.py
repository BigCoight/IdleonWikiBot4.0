"""The Minehead's upgrades."""

from __future__ import annotations

from idleonwikibot.models.world_7.sushi import SushiStationUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import curves_from_fills
from idleonwikibot.repos.world_7.minehead.minehead_upgrade_fill_repo import (
    MineheadUpgradeFillRepo,
)


class MineheadUpgradeRepo(Repository[SushiStationUpgrade]):
    """`MineheadUPG`, keyed by the upgrade's name.

    The same six columns as the sushi station's upgrades, so it shares that
    model. There is no interface order for these -- the sushi table has one in
    `Research`, and nothing equivalent points at this -- so `display_order`
    stays at its default rather than being invented.
    """

    sections = ("MineheadUPG",)
    place = Place("Minehead")

    fills: MineheadUpgradeFillRepo

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                upgrade = SushiStationUpgrade.from_row(row)
            except ValueError as error:
                self.version.problem(f"MineheadUPG row {index}: {error}")
                continue
            self.add(str(upgrade.name), upgrade)
        curves_from_fills(self.by_key.values(), self.fills.as_list)
