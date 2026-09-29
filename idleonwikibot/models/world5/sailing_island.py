"""One sailing island."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText


class SailingIsland(Model):
    """An island, its distance, and what it holds.

    The name is not in `IslandInfo` at all: **all 17 rows carry the same first
    column, the literal `Sahara`**, so that column is not read -- it identifies
    nothing and repeating it on every row would look like data. The names come
    from `overrides/tables/sailing_islands.toml` rather than a list in code.

    ``artifacts`` is read from the parallel `IslandInfobox` section at the same
    position, which is the only place the count appears; ``map_x`` and ``map_y``
    come from the same row, and ``dock_x`` and ``dock_y`` from the island's
    route in `SailingMapPaths`.

    **``position`` is not where the island is on the map.** It is `0,0` for the
    first island and the same `764,426` for the last three. The island's centre
    is ``map_x``, ``map_y``: the point the Sailing screen tests the mouse against.
    """

    name: str
    distance: Count = at(1)
    relic_1: Count = at(2)
    relic_2: Count = at(3)
    relic_3: Count = at(4)
    unlock_quantity: Count = at(5)
    #: A string, deliberately. Two of the 17 rows read `4.6.3` and `9.11`, which
    #: are not numbers, so a numeric type swallows them. What they are is on the
    #: developer question list.
    x1: DisplayText = at(6)
    #: An `x,y` pair the interface points at, as one string.
    position: DisplayText = at(7)
    exp_per_trip: Count = at(8)

    #: How many artifacts the island can turn up, from `IslandInfobox`.
    artifacts: Count = 0
    #: The island's centre on the Sailing screen, in the screen's coordinates:
    #: `IslandInfobox` columns 3 and 4. None where the row does not reach them.
    map_x: Count | None = None
    map_y: Count | None = None
    #: The last point of the island's `SailingMapPaths` route, where a boat
    #: docks and the screen draws its marker. None where the island has no route.
    dock_x: Count | None = None
    dock_y: Count | None = None

    class Meta:
        width = 9
        match_on = "name"

    def render(self) -> str:
        return f"{self.name} ({self.distance})"
