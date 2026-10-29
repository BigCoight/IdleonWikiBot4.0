"""The Hole's villager buildings."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_5.the_caverns.building import HoleBuilding
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section, Value
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `HolesInfo` holding the interface order. The game's own logic
#: annotates it `BuildCost`.
BUILDING_ORDER = section_index("HolesInfo", "BuildCost")


class HoleBuildingRepo(Repository[HoleBuilding]):
    """`HolesBuildings` and `HolesInfo[40]`, keyed by the building's name.

    **`HolesInfo[40]` lists rows by position, not positions by row**:
    ``BuildCost(t)`` reads ``HolesBuildings[HolesInfo[40][t]]``, so a building's
    position is the ``t`` at which its row number appears. Reading
    ``HolesInfo[40][row]`` as the row's position pairs each building with
    another building's place.

    The section holds one more building than the order places. That building
    keeps its row with no position, and is reported, because a building the
    interface has not been told where to draw is a fact about the game rather
    than a row to lose.
    """

    buildings = Section(Texts, "HolesBuildings")
    order_values = Value(Texts, "HolesInfo", entry=BUILDING_ORDER)
    columns_from = "HolesBuildings"
    place = Place("The Caverns")

    def build(self) -> None:
        rows = [one.values for one in self.buildings.values()]
        order = self.order_values.values
        positions: dict[int, int] = {}
        for position, raw in enumerate(order):
            row = int(float(raw))
            if not 0 <= row < len(rows):
                self.version.problem(
                    f"HolesInfo[{BUILDING_ORDER}][{position}] names row {row}, "
                    f"which HolesBuildings has not got"
                )
                continue
            if row in positions:
                self.version.problem(
                    f"HolesInfo[{BUILDING_ORDER}] places HolesBuildings row {row} "
                    f"at {positions[row]} and again at {position}; the first is kept"
                )
                continue
            positions[row] = position
        unplaced = [index for index in range(len(rows)) if index not in positions]
        if unplaced:
            self.version.problem(
                f"HolesBuildings holds {len(rows)} building(s) and "
                f"HolesInfo[{BUILDING_ORDER}] places {len(order)}; row(s) "
                f"{unplaced} keep their rows with no position"
            )
        for index, columns in enumerate(rows):
            try:
                building = HoleBuilding.from_row(columns, position=positions.get(index))
            except ValueError as error:
                self.version.problem(f"HolesBuildings row {index}: {error}")
                continue
            self.add(str(building.name), building)
