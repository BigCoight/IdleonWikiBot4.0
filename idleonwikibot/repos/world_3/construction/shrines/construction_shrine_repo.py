"""Shrine."""

from __future__ import annotations

from idleonwikibot.models.world_3.construction.shrines.construction_shrine import (
    ConstructionShrine,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class ConstructionShrineRepo(Repository[ConstructionShrine]):
    rows = Section(ConstructionShrine, "ShrineInfo")
    place = Place("Construction", "Shrines")
    row_key = "name"
