"""What the Harp's next note costs, by the notes owned (``HarpNewNote_Cost``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import BUFF_CAVERN_RULES
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule

#: The counts of notes a next note is bought at: the game buys one only while fewer than 9 are owned.
HARP_NOTES = pending(range(0, 9), why="fact: a note is bought only while 9 > Holes[11][20], CanWeAfford_Harp in buff_cavern_rules")


class HarpNoteCostRepo(SteppedRepo):
    """What the next note costs at each count of notes owned, paid in the note before it."""

    place = Place("The Caverns", "The Harp")
    declared = Rule(BUFF_CAVERN_RULES, "HarpNewNote_Cost", mode=Mode.STEPPED)
    steps = HARP_NOTES
