"""Cooking's spices and the territories that forage them."""

from __future__ import annotations

import math

from idleonwikibot.facts.world_4.cooking.cooking_spices import COOKING_SPICES
from idleonwikibot.facts.world_4.cooking.recipe_rules import RECIPE_RULES
from idleonwikibot.models.world_4.cooking.cooking_spice import CookingSpice
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world_4.breeding.breeding_territory_fight_repo import (
    BreedingTerritoryFightRepo,
)


class CookingSpiceRepo(Repository[CookingSpice]):
    """Every spice, keyed by its index, with its territory and its own meal.

    A spice's index is the ``RANDOlist`` place the ``recipe_rules`` fact names
    for the spices' own meals; its territory's row follows the
    ``cooking_spices`` fact's ``TerritoryID`` (one territory row forages no
    spice).

    A build extracted before the facts existed holds nothing here.
    """
    place = Place("Cooking", plumbing=True)

    rando: RandoListRepo
    territories: BreedingTerritoryFightRepo

    def build(self) -> None:
        mapping = self.fact(COOKING_SPICES)
        rules = self.fact(RECIPE_RULES)
        if mapping is None or rules is None:
            return
        singles = self.rando.as_list[rules.singles].elements
        rows = self.territories.as_list
        for index, meal in enumerate(singles):
            row = round(index + math.floor((index + mapping.offset) / mapping.per))
            if row >= len(rows):
                self.version.problem(f"spice {index} maps to territory row {row}, past the table")
                continue
            self.add(str(index), CookingSpice(
                index=index, territory=row, fight=rows[row].battle_name, meal=int(meal)))
