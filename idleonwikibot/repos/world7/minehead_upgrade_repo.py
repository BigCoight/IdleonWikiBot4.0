"""The Minehead's upgrades."""

from __future__ import annotations

from idleonwikibot.models.world7.sushi import SushiStationUpgrade
from idleonwikibot.repos.base import Repository


class MineheadUpgradeRepo(Repository[SushiStationUpgrade]):
    """`MineheadUPG`, keyed by the upgrade's name.

    The same six columns as the sushi station's upgrades, so it shares that
    model. There is no interface order for these -- the sushi table has one in
    `Research`, and nothing equivalent points at this -- so `display_order`
    stays at its default rather than being invented.
    """

    sections = ("MineheadUPG",)
    category = "Worlds/7"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                upgrade = SushiStationUpgrade.from_row(row)
            except ValueError as error:
                self.version.problem(f"MineheadUPG row {index}: {error}")
                continue
            self.add(str(upgrade.name), upgrade)
