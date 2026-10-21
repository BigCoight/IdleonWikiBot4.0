"""The Minehead's upgrades."""

from __future__ import annotations

from idleonwikibot.models.world7.sushi import SushiStationUpgrade
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.world7.minehead_upgrade_fill_repo import MineheadUpgradeFillRepo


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
        self._fills()

    def _fills(self) -> None:
        """Each row's curves from the Minehead screen's fills, joined by its place among the keyed rows."""
        held = {int(one.row): one for one in self.fills.as_list}
        for at, one in enumerate(self.by_key.values()):
            found = held.get(at)
            if found is None:
                continue
            one.dollar_curve = found.curve
