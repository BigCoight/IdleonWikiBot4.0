"""Shrine."""

from __future__ import annotations

from idleonwikibot.models.world_3.construction.shrines.construction_shrine import (
    ConstructionShrine,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class ConstructionShrineRepo(Repository[ConstructionShrine]):
    rows = Section(ConstructionShrine, "ShrineInfo")
    place = Place("Construction", "Shrines")

    def build(self) -> None:
        self.add_rows(self.rows, key="name")
