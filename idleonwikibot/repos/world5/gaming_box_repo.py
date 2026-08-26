"""GamingBox."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_box import GamingBox
from idleonwikibot.repos.base import Repository


class GamingBoxRepo(Repository[GamingBox]):
    sections = ("GamingBoxes",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GamingBox.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GamingBoxes row {index}: {error}")
                continue
            self.add(str(row.name), row)
