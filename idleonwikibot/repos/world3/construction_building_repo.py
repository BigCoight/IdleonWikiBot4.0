"""Construction buildings."""

from __future__ import annotations

from idleonwikibot.models.common.component import component_for
from idleonwikibot.models.world3.construction_building import ConstructionBuilding
from idleonwikibot.repos.base import Repository

#: The two level-up costs: item names here, quantities four columns along.
COST_COLUMNS = (4, 5)
QUANTITY_OFFSET = 2
EMPTY = "Blank"

#: The game packs description and bonus into one column, separated by this.
#: **Written with the game's underscores**, because that is how the column
#: arrives: the spaced form of this marker matches nothing and leaves `bonus`
#: empty on every row, which is what it did. Splitting the column as it arrives
#: rather than a despaced copy also keeps both halves' original text, which the
#: display type carries alongside the readable form.
BONUS_MARKER = "@_Current_Bonuses:_@"


class ConstructionBuildingRepo(Repository[ConstructionBuilding]):
    sections = ("TowerInfo",)
    category = "Worlds/3"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            if len(row) < 11:
                self.version.problem(f"TowerInfo row {index}: only {len(row)} columns")
                continue
            parts = row[1].split(BONUS_MARKER)
            try:
                building = ConstructionBuilding(
                    name=row[0],
                    description=parts[0],
                    bonus=parts[1] if len(parts) > 1 else "",
                    level_up_req=[
                        component_for(row[at], row[at + QUANTITY_OFFSET])
                        for at in COST_COLUMNS
                        if row[at] != EMPTY
                    ],
                    max_level=row[8],
                    cost_increment=row[9],
                    bonus_increment=row[2:4],
                    misc=row[10],
                )
            except ValueError as error:
                self.version.problem(f"TowerInfo row {index}: {error}")
                continue
            self.add(building.name, building)
