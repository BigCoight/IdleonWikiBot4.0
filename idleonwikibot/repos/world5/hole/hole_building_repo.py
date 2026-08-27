"""The Hole's villager buildings."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.building import HoleBuilding
from idleonwikibot.repos.base import Repository

#: The entry of `HolesInfo` holding the interface order. The game's own logic
#: annotates it `BuildCost`.
BUILDING_ORDER = 40


class HoleBuildingRepo(Repository[HoleBuilding]):
    """`HolesBuildings` and `HolesInfo[40]`, keyed by the building's name.

    The two are joined by position. They do not have the same length -- the
    section holds one more building than the order does -- and 3.0 zipped them,
    which silently dropped the building with no order. Here the extra keeps its
    row and is reported, because a building the interface has not been told where
    to draw is a fact about the game rather than a row to lose.
    """

    sections = ("HolesBuildings", "HolesInfo")
    columns_from = "HolesBuildings"
    category = "Worlds/5/Hole"

    def build(self) -> None:
        rows = self.section("HolesBuildings")
        order = self.section("HolesInfo")[BUILDING_ORDER]
        if len(order) != len(rows):
            self.version.problem(
                f"HolesBuildings holds {len(rows)} building(s) and "
                f"HolesInfo[{BUILDING_ORDER}] orders {len(order)}; the "
                f"{abs(len(rows) - len(order))} without an order keep their rows"
            )
        for index, row in enumerate(rows):
            try:
                building = HoleBuilding.from_row(
                    row,
                    display_order=order[index] if index < len(order) else -1,
                )
            except ValueError as error:
                self.version.problem(f"HolesBuildings row {index}: {error}")
                continue
            self.add(str(building.name), building)
