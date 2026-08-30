"""The sailing islands."""

from __future__ import annotations

from idleonwikibot.models.world5.island_info import IslandInfo
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load

#: Which column of `IslandInfobox` holds the island's artifact count.
ARTIFACTS = 2


class IslandInfoRepo(Repository[IslandInfo]):
    """`IslandInfo` and `IslandInfobox`, keyed by the island's name.

    Two sections read side by side and joined by position: the *n*th row of each
    is the same island. The name is in neither -- `IslandInfo`'s first column is
    an internal label, `Sahara` for `Safari Island` -- so it comes from
    `overrides/tables/sailing_islands.toml`.

    A row past the end of that list is named by its position rather than being
    dropped: the game ships one spare row, and its first column is the same
    `Sahara` every other row carries, so there is no label to fall back on.
    """

    sections = ("IslandInfo", "IslandInfobox")
    columns_from = "IslandInfo"
    category = "Worlds/5"

    def build(self) -> None:
        rows = self.section("IslandInfo")
        boxes = self.section("IslandInfobox")
        names = [str(name) for name in load("sailing_islands")["names"]]

        if len(boxes) != len(rows):
            self.version.problem(
                f"IslandInfo holds {len(rows)} island(s) and IslandInfobox "
                f"{len(boxes)}; they are joined by position"
            )

        for index, row in enumerate(rows):
            artifacts = 0
            if index < len(boxes) and len(boxes[index]) > ARTIFACTS:
                artifacts = boxes[index][ARTIFACTS]
            name = names[index] if index < len(names) else f"Island {index}"
            try:
                island = IslandInfo.from_row(row, name=name, artifacts=artifacts)
            except ValueError as error:
                self.version.problem(f"IslandInfo row {index}: {error}")
                continue
            self.add(name, island)
