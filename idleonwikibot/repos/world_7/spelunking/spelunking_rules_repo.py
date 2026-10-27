"""Spelunking's loose constants: character slots and run bonuses."""

from __future__ import annotations

from idleonwikibot.models.world_7.spelunking.spelunking_rules import SpelunkingRules
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rules_repository import RulesRepository

#: The one row.
ONLY = "spelunking"


class SpelunkingRulesRepo(RulesRepository[SpelunkingRules]):
    """Spelunking's loose constants: character slots and run bonuses.

    One row, ``spelunking``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("Spelunky",)
    place = Place("Spelunking")

    def build(self) -> None:
        self.add(
            ONLY,
            SpelunkingRules(
                character_slots=[int(float(one)) for one in self._entry("Spelunky", 0)],
                run_bonus_texts=list(self._entry("Spelunky", 2)),
            ),
        )
