"""Cooking's loose constants: what spices lead to and the odds of a new recipe."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world4.cooking_rules import CookingRules
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place

#: The one row.
ONLY = "cooking"


class CookingRulesRepo(Repository[CookingRules]):
    """Cooking's loose constants: what spices lead to and the odds of a new recipe.

    One row, ``cooking``. A value whose entry the build lacks is left empty and
    reported.
    """

    sections = ("RANDOlist",)
    place = Place("Cooking")

    def build(self) -> None:
        self.add(
            ONLY,
            CookingRules(
                spice_recipe_numbers=[int(float(one)) for one in (listed(self, "id_unique_recipe_spices") or [])],
                new_recipe_odds=[float(one) for one in (listed(self, "specific_recipe_odds") or [])],
            ),
        )

    def _entry(self, section: str, index: int) -> list[Any]:
        """Entry ``index`` of ``section``, or empty with a problem recorded."""
        found: list[Any] = self.section(section)
        if index >= len(found):
            self.version.problem(f"{section} has no entry {index}")
            return []
        return list(found[index])
