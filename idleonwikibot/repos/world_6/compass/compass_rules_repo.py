"""The Compass's loose constants: which monsters drop its coins."""

from __future__ import annotations

from idleonwikibot.models.world_6.compass.compass_rules import CompassRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository

#: The one row.
ONLY = "compass"


class CompassRulesRepo(RulesRepository[CompassRules]):
    """The Compass's loose constants: which monsters drop its coins.

    One row, ``compass``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Compass")

    def build(self) -> None:
        self.add(
            ONLY,
            CompassRules(
                coin_monsters=[str(one) for one in self._entry("RANDOlist", 112)],
            ),
        )
