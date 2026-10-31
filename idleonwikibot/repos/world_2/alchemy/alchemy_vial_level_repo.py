"""What a vial costs to raise by one level."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Wholes
from idleonwikibot.models.world_2.alchemy.alchemy_vial_level import AlchemyVialLevel
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class AlchemyVialLevelRepo(Repository[AlchemyVialLevel]):
    """`AlchemyVialQTYreq`, one row per level, keyed by the vial's current level.

    One list shared by every vial: the game's ``VialCosts`` rule reads
    ``AlchemyVialQTYreq[level]`` with the vial's current level.
    """

    levels = Section(Wholes, "AlchemyVialQTYreq", one=True)
    place = Place("Alchemy")

    def build(self) -> None:
        for level, value in enumerate(self.levels.values):
            try:
                row = AlchemyVialLevel(level=level, material_required=value)
            except ValueError as error:
                self.version.problem(f"AlchemyVialQTYreq[{level}]: {error}")
                continue
            self.add(str(level), row)
