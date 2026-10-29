"""The star chart's constellations."""

from __future__ import annotations

import string

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.star_signs.star_chart_constellation import (
    StarChartConstellation,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import maps_per_world
from idleonwikibot.repos._core.places import Place

#: A padding row: every column is the game's blank.
BLANK = "_"


class StarChartConstellationRepo(Repository[StarChartConstellation]):
    """`StarQuests`, keyed by a world letter and a number within that world.

    `A1`, `B3`, `E2` -- the naming the wiki uses. The world comes from the map
    index divided by the game's fixed maps-per-world, and the number counts
    within it, so both are derived from the row rather than from where the row
    happens to sit. Counting rows and subtracting a hand-written offset per
    world is a table of positions written as arithmetic.

    The five all-blank rows are the game's padding: kept in the ordered view,
    where position is what the star chart indexes, and out of the keyed one.
    """

    rows = Section(Texts, "StarQuests")
    place = Place("Star Signs")

    def build(self) -> None:
        per_world = maps_per_world()
        seen: dict[int, int] = {}
        for index, quest in self.rows.items():
            row = quest.values
            if all(str(value) == BLANK for value in row):
                self.append(
                    StarChartConstellation(
                        name=f"Filler{index}",
                        map_index=0,
                        x=0,
                        y=0,
                        requirement_min=0,
                        requirement_max=0,
                        players_required=0,
                        star_chart_points=0,
                        requirement="",
                        kind=0,
                    )
                )
                continue
            try:
                world = int(str(row[0])) // per_world
            except ValueError:
                self.version.problem(
                    f"StarQuests row {index} has map index {row[0]!r}, so which "
                    f"world its constellation is in cannot be worked out"
                )
                continue
            seen[world] = seen.get(world, 0) + 1
            name = f"{_letter(world)}{seen[world]}"
            try:
                self.add(name, StarChartConstellation.from_row(row, name=name))
            except ValueError as error:
                self.version.problem(f"StarQuests row {index}: {error}")

    def is_placeholder(self, key: str, value: StarChartConstellation) -> bool:
        return key.startswith("Filler")


def _letter(world: int) -> str:
    """`A` for world 0, `B` for 1, and so on past `Z` as `AA`."""
    letters = string.ascii_uppercase
    if world < len(letters):
        return letters[world]
    return letters[world // len(letters) - 1] + letters[world % len(letters)]
