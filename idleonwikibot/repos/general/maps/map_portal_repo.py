"""What each map's portals cost."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.plain_values import (
    FigureRows,
    flag_of,
    whole_of,
    wholes_of,
)
from idleonwikibot.models.general.maps.map_info import MapInfo
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.overrides.constants.general.maps import LABEL_WIDTH
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: Lists in a `MapDetails` row: the portal requirements, then a list whose first
#: value is the crowd limit, then the map's label position on the world map.
PORTALS = section_column(0)
CROWD = section_column(1)
LABEL = section_column(2)

#: The label list: `x`, `y`, then whether the node waits for the map to unlock.
LABEL_X = section_column(0)
LABEL_Y = section_column(1)
LABEL_UNLOCK_ONLY = section_column(2)

#: The world map draws a node only where `y` is below this (`800>y` in its draw
#: loop), so `9999`, and the `900` one map carries, are the game's mark for a
#: map it does not show. Not a coordinate.
DRAWN_BELOW = bot_parameter(800, why="a bound, step or probe of the bot's own search, not a value of the game")


class MapPortalRepo(Repository[MapInfo]):
    """Portal requirements and crowd limits, keyed by map index.

    The key is the index as a string, because these are joined to the other map
    tables by position and the section carries no name of its own.

    `MapRepo` carries the portal requirements and crowd limit under the map's
    own name, which is what the index meant all along.

    A row whose label list is not three values is reported and published with
    no label position rather than dropped: its portals are still the game's.
    """

    details = Section(FigureRows, "MapDetails")
    place = Place("Maps")

    def build(self) -> None:
        for index, detail in self.details.items():
            row = detail.values
            if len(row) <= CROWD or not row[CROWD]:
                self.version.problem(
                    f"MapDetails[{index}] holds {len(row)} list(s); expected the "
                    f"portal requirements at [{PORTALS}] and a crowd limit at "
                    f"[{CROWD}][0]"
                )
                continue
            label: list[int | float | None] = list(row[LABEL]) if len(row) > LABEL else []
            if len(label) != LABEL_WIDTH:
                self.version.problem(
                    f"MapDetails[{index}][{LABEL}] is {label!r}; expected "
                    f"{LABEL_WIDTH} values, the world-map label's x, y and one more"
                )
                label = [None] * LABEL_WIDTH
            try:
                info = MapInfo(
                    id=index,
                    portal_requirements=wholes_of(row[PORTALS]),
                    max_on_screen=whole_of(row[CROWD][0]),
                    world_map_label_x=whole_of(label[LABEL_X]) if _shown(label) else None,
                    world_map_label_y=whole_of(label[LABEL_Y]) if _shown(label) else None,
                    world_map_unlock_only=flag_of(label[LABEL_UNLOCK_ONLY] or 0),
                )
            except ValueError as error:
                self.version.problem(f"MapDetails[{index}]: {error}")
                continue
            self.add(str(index), info)


def _shown(label: list[Any]) -> bool:
    """Whether the world map draws this node at all."""
    y = label[LABEL_Y]
    return y is not None and float(y) < DRAWN_BELOW
