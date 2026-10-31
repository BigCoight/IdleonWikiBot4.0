"""The sushi station's upgrades."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.sushi import SushiStationUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.screen_fill import curves_from_fills
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_7.sushi_station.sushi_upgrade_fills_repo import (
    SushiUpgradeFillsRepo,
)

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
    sushi_upg_lists = Section(Texts, "SushiUPG")
    research_lists = Section(Texts, "Research")
    columns_from = "SushiUPG"
    place = Place("Sushi Station")

    fills: SushiUpgradeFillsRepo

    def build(self) -> None:
        rows = values_by_position(self.sushi_upg_lists)
        order = self.research_lists[UPGRADE_ORDER].values

        if len(order) != len(rows):
            self.version.problem(
                f"SushiUPG holds {len(rows)} upgrade(s) and Research"
                f"[{UPGRADE_ORDER}] orders {len(order)}"
            )
        places: dict[int, int] = {}
        for position, which in enumerate(order):
            try:
                places[int(which)] = position
            except (TypeError, ValueError):
                self.version.problem(
                    f"Research[{UPGRADE_ORDER}] position {position} reads "
                    f"{which!r}, which is not an upgrade index"
                )

        for index, row in rows.items():
            try:
                upgrade = SushiStationUpgrade.from_row(
                    row, display_order=places.get(index, -1)
                )
            except ValueError as error:
                self.version.problem(f"SushiUPG row {index}: {error}")
                continue
            self.add(str(upgrade.name), upgrade)
        curves_from_fills(self.by_key.values(), self.fills.as_list)
