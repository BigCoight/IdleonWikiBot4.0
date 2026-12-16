"""The Jade Emporium's loose constants: the golden foods its bonus covers."""

from __future__ import annotations

from idleonwikibot.models.world_6.sneaking.jade_emporium.jade_emporium_rules import (
    JadeEmporiumRules,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository

#: The one row.
ONLY = "jade_emporium"


class JadeEmporiumRulesRepo(RulesRepository[JadeEmporiumRules]):
    """The Jade Emporium's loose constants: the golden foods its bonus covers.

    One row, ``jade_emporium``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("NinjaInfo",)
    place = Place("Sneaking", "Jade Emporium", plumbing=True)

    def build(self) -> None:
        self.add(
            ONLY,
            JadeEmporiumRules(
                golden_foods=[str(one) for one in self._entry("NinjaInfo", 29)[2::3]],
            ),
        )
