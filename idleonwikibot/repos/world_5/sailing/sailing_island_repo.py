"""The sailing islands."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import FigureRows, Figures, Texts
from idleonwikibot.models.world_5.sailing.sailing_island import SailingIsland
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place

#: Which columns of `IslandInfobox` hold the island's artifact count and its
#: centre on the Sailing screen.
ARTIFACTS = section_column(2)
MAP_X = section_column(3)
MAP_Y = section_column(4)


class SailingIslandRepo(Repository[SailingIsland]):
    """`IslandInfo`, `IslandInfobox` and `SailingMapPaths`, keyed by the island's name.

    Three sections read side by side and joined by position: the *n*th row of
    each is the same island. The name is in neither -- `IslandInfo`'s first column is
    an internal label, `Sahara` for `Safari Island` -- so it comes from
    `overrides/tables/sailing_islands.toml`.

    A row past the end of that list is named by its position rather than being
    dropped: the game ships one spare row, and its first column is the same
    `Sahara` every other row carries, so there is no label to fall back on.
    """

    islands = Section(Texts, "IslandInfo")
    infoboxes = Section(Figures, "IslandInfobox")
    map_paths = Section(FigureRows, "SailingMapPaths")
    columns_from = "IslandInfo"
    place = Place("Sailing")

    def build(self) -> None:
        rows = [one.values for one in self.islands.values()]
        boxes = [one.values for one in self.infoboxes.values()]
        names = [str(name) for name in load("sailing_islands")["names"]]

        if len(boxes) != len(rows):
            self.version.problem(
                f"IslandInfo holds {len(rows)} island(s) and IslandInfobox "
                f"{len(boxes)}; they are joined by position"
            )

        paths = [one.values for one in self.map_paths.values()]
        if len(paths) != len(rows):
            self.version.problem(
                f"IslandInfo holds {len(rows)} island(s) and SailingMapPaths "
                f"{len(paths)} route(s); they are joined by position"
            )

        # The game ships one spare row past the last island; more than that is an
        # island the names do not cover, fewer a name with no island.
        if not len(names) <= len(rows) <= len(names) + 1:
            self.version.problem(
                f"IslandInfo holds {len(rows)} row(s) and sailing_islands names "
                f"{len(names)} island(s), one spare row aside"
            )
        for index, row in enumerate(rows):
            box = boxes[index] if index < len(boxes) else []
            route = paths[index] if index < len(paths) else []
            dock: list[int | float | None] = list(route[-1]) if route else [None, None]
            name = names[index] if index < len(names) else f"Island {index}"
            try:
                island = SailingIsland.from_row(
                    row,
                    name=name,
                    artifacts=box[ARTIFACTS] if len(box) > ARTIFACTS else 0,
                    map_x=box[MAP_X] if len(box) > MAP_Y else None,
                    map_y=box[MAP_Y] if len(box) > MAP_Y else None,
                    dock_x=dock[0],
                    dock_y=dock[1],
                )
            except ValueError as error:
                self.version.problem(f"IslandInfo row {index}: {error}")
                continue
            self.add(name, island)
