"""The sushi station's upgrades."""

from __future__ import annotations

from idleonwikibot.models.world7.sushi import SushiStationUpgrade
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import section_index
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.world7.sushi_upgrade_fills_repo import SushiUpgradeFillsRepo

#: The entry of `Research` holding the order the interface lists upgrades in.
#: The game's own logic annotates it `UpgCost`.
UPGRADE_ORDER = section_index("Research", "SushiUpgradeOrder")


class SushiStationUpgradeRepo(Repository[SushiStationUpgrade]):
    """`SushiUPG` and `Research[32]`, keyed by the upgrade's name.

    `Research[32]` is a permutation of the upgrades: its *n*th entry is the
    upgrade shown *n*th. A mismatch is reported rather than raised and the
    upgrades are still published, because an interface order nobody can read is
    a smaller
    loss than 45 upgrades.
    """

    sections = ("SushiUPG", "Research")
    columns_from = "SushiUPG"
    place = Place("Sushi Station")

    fills: SushiUpgradeFillsRepo

    def build(self) -> None:
        rows = self.section("SushiUPG")
        order = self.section("Research")[UPGRADE_ORDER]

        if len(order) != len(rows):
            self.version.problem(
                f"SushiUPG holds {len(rows)} upgrade(s) and Research"
                f"[{UPGRADE_ORDER}] orders {len(order)}"
            )
        places = {}
        for position, which in enumerate(order):
            try:
                places[int(which)] = position
            except (TypeError, ValueError):
                self.version.problem(
                    f"Research[{UPGRADE_ORDER}] position {position} reads "
                    f"{which!r}, which is not an upgrade index"
                )

        for index, row in enumerate(rows):
            try:
                upgrade = SushiStationUpgrade.from_row(
                    row, display_order=places.get(index, -1)
                )
            except ValueError as error:
                self.version.problem(f"SushiUPG row {index}: {error}")
                continue
            self.add(str(upgrade.name), upgrade)
        self._fills()

    def _fills(self) -> None:
        """Each row's curves from the Sushi Station screen's fills, joined by its place among the keyed rows."""
        held = {int(one.row): one for one in self.fills.as_list}
        for at, one in enumerate(self.by_key.values()):
            found = held.get(at)
            if found is None:
                continue
            one.dollar_curve = found.curve
