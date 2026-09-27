"""What each map's portals cost."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.map_info import MapInfo
from idleonwikibot.repos.base import Repository

#: Lists in a `MapDetails` row: the portal requirements, then a list whose first
#: value is the crowd limit, then the map's label position on the world map.
PORTALS, CROWD, LABEL = 0, 1, 2

#: The label list: `x`, `y`, then a value with no established meaning.
LABEL_X, LABEL_Y = 0, 1
LABEL_WIDTH = 3

#: The game's mark for a map the world map does not show. Not a coordinate.
NOT_SHOWN = 9999


class MapPortalsRepo(Repository[MapInfo]):
    """Portal requirements and crowd limits, keyed by map index.

    The key is the index as a string, because these are joined to the other map
    tables by position and the section carries no name of its own.

    `MapRepo` carries the portal requirements and crowd limit under the map's
    own name, which is what the index meant all along.

    A row whose label list is not three values is reported and published with
    no label position rather than dropped: its portals are still the game's.
    """

    sections = ("MapDetails",)
    category = "Misc"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            if len(row) <= CROWD or not row[CROWD]:
                self.version.problem(
                    f"MapDetails[{index}] holds {len(row)} list(s); expected the "
                    f"portal requirements at [{PORTALS}] and a crowd limit at "
                    f"[{CROWD}][0]"
                )
                continue
            label = row[LABEL] if len(row) > LABEL else []
            if len(label) != LABEL_WIDTH:
                self.version.problem(
                    f"MapDetails[{index}][{LABEL}] is {label!r}; expected "
                    f"{LABEL_WIDTH} values, the world-map label's x, y and one more"
                )
                label = [None] * LABEL_WIDTH
            try:
                info = MapInfo(
                    id=index,
                    portal_requirements=row[PORTALS],
                    max_on_screen=row[CROWD][0],
                    world_map_label_x=_shown(label[LABEL_X]),
                    world_map_label_y=_shown(label[LABEL_Y]),
                )
            except ValueError as error:
                self.version.problem(f"MapDetails[{index}]: {error}")
                continue
            self.add(str(index), info)


def _shown(value: Any) -> Any:
    """A label coordinate, or ``None`` for the game's "not on the world map"."""
    return None if value == NOT_SHOWN else value
