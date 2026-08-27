"""The sushi station's upgrades."""

from __future__ import annotations

from idleonwikibot.models.world7.sushi import SushiStationUpgrade
from idleonwikibot.repos.base import Repository

#: The entry of `Research` holding the order the interface lists upgrades in.
#: The game's own logic annotates it `UpgCost`.
UPGRADE_ORDER = 32


class SushiStationUpgradeRepo(Repository[SushiStationUpgrade]):
    """`SushiUPG` and `Research[32]`, keyed by the upgrade's name.

    `Research[32]` is a permutation of the upgrades: its *n*th entry is the
    upgrade shown *n*th. 3.0 raised outright if the two lengths differed or the
    permutation was not complete; a mismatch is reported here and the upgrades
    are still published, because an interface order nobody can read is a smaller
    loss than 45 upgrades.
    """

    sections = ("SushiUPG", "Research")
    columns_from = "SushiUPG"
    category = "Worlds/7"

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
