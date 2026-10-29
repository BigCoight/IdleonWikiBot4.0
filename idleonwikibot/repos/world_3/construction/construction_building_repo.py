"""Construction buildings."""

from __future__ import annotations

from idleonwikibot.models._core.common.component import component_for
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_3.construction.construction_building import (
    ConstructionBuilding,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The `RANDOlist` entries read at the building's position.
REQUIREMENT_BASES, UNBUILT = "tower_building_part", "unbuilt_tower_desc"

#: The two level-up costs: item names here, quantities four columns along.
COST_COLUMNS = section_column((4, 5))
QUANTITY_OFFSET = section_column(2)
EMPTY = "Blank"

#: The game packs description and bonus into one column, separated by this.
#: **Written with the game's underscores**, because that is how the column
#: arrives: the spaced form of this marker matches nothing and leaves `bonus`
#: empty on every row, which is what it did. Splitting the column as it arrives
#: rather than a despaced copy also keeps both halves' original text, which the
#: display type carries alongside the readable form.
BONUS_MARKER = "@_Current_Bonuses:_@"


class ConstructionBuildingRepo(Repository[ConstructionBuilding]):
    towers = Section(Texts, "TowerInfo")
    place = Place("Construction")

    def build(self) -> None:
        bases = self._listing(REQUIREMENT_BASES)
        unbuilt = self._listing(UNBUILT)
        for index, tower in self.towers.items():
            row = tower.values
            if len(row) < 11:
                self.version.problem(f"TowerInfo row {index}: only {len(row)} columns")
                continue
            parts = row[1].split(BONUS_MARKER)
            try:
                building = ConstructionBuilding.model_validate({
                    "name": row[0],
                    "description": parts[0],
                    "bonus": parts[1] if len(parts) > 1 else "",
                    "level_up_req": [
                        component_for(row[at], row[at + QUANTITY_OFFSET])
                        for at in COST_COLUMNS
                        if row[at] != EMPTY
                    ],
                    "max_level": row[8],
                    "cost_increment": row[9],
                    "bonus_increment": row[2:4],
                    "misc": row[10],
                    "build_requirement_base": _number(_nth(bases, index)),
                    "unbuilt_description": _nth(unbuilt, index),
                })
            except ValueError as error:
                self.version.problem(f"TowerInfo row {index}: {error}")
                continue
            self.add(building.name, building)

    def _listing(self, name: str) -> list[str]:
        """A `RANDOlist` entry's elements, or none with a problem recorded."""
        return listed(self, name) or []


def _nth(values: list[str], index: int) -> str | None:
    """``values[index]``, or ``None`` past the end."""
    return values[index] if index < len(values) else None


def _number(value: str | None) -> float | None:
    """A list's string as a number, or ``None`` where there is none.

    Raises:
        ValueError: If the string is not a number.
    """
    return None if value is None else float(value)
