"""The multipliers a dungeon credit and a dungeon flurbo are picked up at.

Every term but the server's multipliers is the player's, so each is a page input, named as the
game names it: the call and its key, or the save slot it reads where the game names none.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

#: The dungeon actor's run state, as a rule reads it.
DUNGEON = 'PixelHelperActor[9].behaviors.getBehavior("ActorEvents_498")._GenINFO'

#: The terms both multipliers read, by the page's name for each.
SHARED = {
    "FractalIslandBonus": 'RandomEvent("FractalIslandBonus",1,999)',
    "DungeonGenINFO12": f"{DUNGEON}[12]",
    "DungeonPassesUsedAtOnce": 'DungeonStat("DungeonPassesUsedAtOnce")',
    "NONdummies42": "NONdummies[42]",
    "VotingBonusz14": 'Summoning("VotingBonusz",14,0)',
}

DUNGEON_CREDIT_RULES = rules_fact(
    "dungeon_credit_rules", "DungeonCalc", ("DungeonCredit_Bonus", "DungeonCredit_Bonus2"),
    "the multipliers a dropped dungeon credit and flurbo are picked up at",
    {
        "DungeonCredit_Bonus": {
            **SHARED,
            "CardBonus65": "CardBonusREAL(65)",
            "DungeonGenINFO109": f"{DUNGEON}[109]",
            **{f"TraitBonus{trait}": f'DungeonCalc("TraitBonus",{trait})' for trait in range(24, 28)},
        },
        "DungeonCredit_Bonus2": {
            **SHARED,
            "CardBonus67": "CardBonusREAL(67)",
            "GambitBonuses2": 'Holes("GambitBonuses",2,0)',
            "PartySize": 'DungeonStat("PartySize")',
        },
    },
    place=Place("Dungeons"),
)
