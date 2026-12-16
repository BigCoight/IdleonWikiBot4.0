"""What the next jar costs, by the jar types owned (``JarNewJar_Cost``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import BUFF_CAVERN_RULES
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule


class JarCostRepo(SteppedRepo):
    """What the next jar costs at each count of jar types owned, paid in the rupie of that count."""

    place = Place("The Caverns", "Jar Collectibles", plumbing=True)
    declared = Rule(BUFF_CAVERN_RULES, "JarNewJar_Cost", shown="round", mode=Mode.STEPPED)
    bought_while = "CanWeAfford_Jar"
