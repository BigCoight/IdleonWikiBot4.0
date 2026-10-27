"""Cooking's loose constants: what spices lead to and the odds of a new recipe."""

from __future__ import annotations

from idleonwikibot.models.world4.cooking_rules import CookingRules
from idleonwikibot.repos.misc.rando_list_repo import listed
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.rules_repository import RulesRepository

#: The one row.
ONLY = "cooking"


class CookingRulesRepo(RulesRepository[CookingRules]):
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
