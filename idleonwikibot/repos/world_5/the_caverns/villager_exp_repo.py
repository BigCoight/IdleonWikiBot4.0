"""The EXP each villager's level takes (``VillagerExpREQ``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import VILLAGER_RULES
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_5.the_caverns.villager_repo import VillagerRepo


class VillagerExpRepo(SteppedRepo):
    """Each villager's EXP to finish each level, as the screen rounds it."""

    place = Place("The Caverns", plumbing=True)
    declared = Rule(VILLAGER_RULES, "VillagerExpREQ", over=VillagerRepo, args=("index",), shown="round", mode=Mode.STEPPED)
