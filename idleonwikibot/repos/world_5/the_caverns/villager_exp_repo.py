"""The EXP each villager's level takes (``VillagerExpREQ``)."""

from __future__ import annotations

from idleonwikibot.facts.world5.hole.cavern_rules import VILLAGER_RULES
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.declared import Stepped, SteppedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.villager_repo import VillagerRepo

#: The levels the page lists.
LEVELS = bot_parameter(range(1, 200), why="the levels the page lists, a bound of the bot's own")


class VillagerExpRepo(SteppedRepo):
    """Each villager's EXP to finish each level, as the screen rounds it."""

    place = Place("The Caverns")
    stepped = Stepped(VILLAGER_RULES, "VillagerExpREQ", slot="Villager levels", steps=LEVELS,
                      over=VillagerRepo, args=("index",), shown="round")
