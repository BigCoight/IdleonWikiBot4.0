"""The camp's villagers, in the order the game unlocks them."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.camp_row import CampEntry
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.hole_rules_repo import ONLY, HoleRulesRepo


class VillagerRepo(Repository[CampEntry]):
    """Every villager of the camp, by `HoleRules`' descriptions of them."""

    place = Place("The Caverns")

    hole: HoleRulesRepo

    def build(self) -> None:
        held = self.hole.get(ONLY)
        for index, text in enumerate(held.villager_descriptions if held else []):
            self.add(str(index), CampEntry(index=index, text=text))
