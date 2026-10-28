"""The Caverns' growing costs and targets, which the game keeps in ``_customBlock_Holes``::

    MotherlodeEffBase      the efficiency a layered cavern's next layer needs (the screen shows a quarter)
    TotalOreREQ            the resource a layered cavern's next layer takes
    WellOpal_cost          the gravel the well's next opal costs
    HoundNextOpalScoreReq  the Dawg Den score the next opal needs
    Bravery_MonsterHP      the HP of Bravery's next wave
    BellEXPreq             what the bell's next ping costs
    MushKillsLeft          the Gloomies left to defeat for the next opal
    MonarchHP              the Monarch's HP

    VillagerExpREQ         the EXP a villager's level takes (a fact of its own)

Each is stored as the bundle writes it, and the Caverns page runs it at each step it lists.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CAVERN_RULES = rules_fact(
    "cavern_rules", "Holes",
    ("MotherlodeEffBase", "TotalOreREQ", "WellOpal_cost", "HoundNextOpalScoreReq", "Bravery_MonsterHP",
     "BellEXPreq", "MushKillsLeft", "MonarchHP"),
    "the Caverns' layers, opals, waves and pings: what each next step needs or costs",
    place=Place("The Caverns"),
)

VILLAGER_RULES = rules_fact("villager_rules", "Holes", ("VillagerExpREQ",), "the EXP each villager's level takes", place=Place("The Caverns"))
