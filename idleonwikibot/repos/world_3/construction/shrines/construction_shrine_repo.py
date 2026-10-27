"""Shrine."""

from __future__ import annotations

from idleonwikibot.models.world_3.construction.shrines.construction_shrine import (
    ConstructionShrine,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class ConstructionShrineRepo(Repository[ConstructionShrine]):
    sections = ("ShrineInfo",)
    place = Place("Construction", "Shrines")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = ConstructionShrine.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ShrineInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
