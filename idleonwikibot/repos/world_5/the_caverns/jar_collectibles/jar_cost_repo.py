"""What the next jar costs, by the jar types owned (``JarNewJar_Cost``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import BUFF_CAVERN_RULES
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.declared import Stepped, SteppedRepo
from idleonwikibot.repos._core.places import Place

#: The counts of jar types a next jar is bought at: the game buys one only while fewer than 9 are owned.
JARS_OWNED = pending(range(0, 9), why="fact: a jar is bought only while 9 > Holes[11][37], CanWeAfford_Jar in buff_cavern_rules")


class JarCostRepo(SteppedRepo):
    """What the next jar costs at each count of jar types owned, paid in the rupie of that count."""

    place = Place("The Caverns", "Jar Collectibles")
    stepped = Stepped(BUFF_CAVERN_RULES, "JarNewJar_Cost", shown="round")
    steps = JARS_OWNED
