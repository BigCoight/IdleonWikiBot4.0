"""GamingBox."""

from __future__ import annotations

from idleonwikibot.models.world_5.gaming.gaming_box import GamingBox
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class GamingBoxRepo(Repository[GamingBox]):
    sections = ("GamingBoxes",)
    place = Place("Gaming", plumbing=True)

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GamingBox.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GamingBoxes row {index}: {error}")
                continue
            self.add(str(row.name), row)
