"""The Hole's villager buildings: Kaipu's schematics."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.building import HoleBuilding
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class HoleBuildingRepo(Repository[HoleBuilding]):
    """``HolesBuildings``, keyed by the building's name, in its rows' order (the rows ``BuildCost``'s list names)."""

    buildings = Section(HoleBuilding, "HolesBuildings")
    columns_from = "HolesBuildings"
    place = Place("The Caverns")
    row_key = "name"
