"""Cooking's spices and the territories that forage them."""

from __future__ import annotations

import math

from idleonwikibot.models.world4.cooking_spice import CookingSpice
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world4.breeding_territory_fight_repo import (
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

    sections = (FACTS,)
    category = "Worlds/4"

    rando: RandoListRepo
    territories: BreedingTerritoryFightRepo

    def build(self) -> None:
        mapping = code_fact(self, "cooking_spices")
        rules = code_fact(self, "recipe_rules")
        if mapping is None or rules is None:
            return
        singles = self.rando.as_list[rules["singles"]].elements
        rows = self.territories.as_list
        for index, meal in enumerate(singles):
            row = round(index + math.floor((index + mapping["offset"]) / mapping["per"]))
            if row >= len(rows):
                self.version.problem(f"spice {index} maps to territory row {row}, past the table")
                continue
            self.add(str(index), CookingSpice(
                index=index, territory=row, fight=rows[row].battle_name, meal=int(meal)))
