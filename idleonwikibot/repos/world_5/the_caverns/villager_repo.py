"""The Caverns' villagers."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.camp_row import CampEntry
from idleonwikibot.repos._core.across import Across
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class VillagerRepo(Repository[CampEntry]):
    """Every villager of the camp, by ``HolesInfo``'s descriptions of them, keyed by the villager's position."""

    villagers = Across(CampEntry, "HolesInfo", position="index", text="VillagerDescriptions")
    place = Place("The Caverns")
