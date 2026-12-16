"""What the Harp's next note costs, by the notes owned (``HarpNewNote_Cost``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import BUFF_CAVERN_RULES
from idleonwikibot.repos._core.declared import SteppedRepo
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule


class HarpNoteCostRepo(SteppedRepo):
    """What the next note costs at each count of notes owned, paid in the note before it."""

    place = Place("The Caverns", "The Harp", plumbing=True)
    declared = Rule(BUFF_CAVERN_RULES, "HarpNewNote_Cost", mode=Mode.STEPPED)
    bought_while = "CanWeAfford_Harp"
