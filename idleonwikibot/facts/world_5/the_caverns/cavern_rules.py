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
    HarpNewNote_Cost       the harp's next note, by the notes owned (a fact of its own, with the next two)
    JarNewJar_Cost         the next jar, by the jar types owned
    LampWishCost           wish t's next wish, by the wishes of it made
    CanWeAfford_Harp       whether the next note can be bought (fewer than the most notes owned, and paid)
    CanWeAfford_Jar        whether the next jar can be bought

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
    page_inputs={"Bravery_MonsterHP": {"wave": 'PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670")._GenINFO[76]'}},
    place=Place("The Caverns"),
)

VILLAGER_RULES = rules_fact("villager_rules", "Holes", ("VillagerExpREQ",), "the EXP each villager's level takes",
                            place=Place("The Caverns"))

STUDY_RULES = rules_fact(
    "study_rules", "Holes2", ("StudyBolaiaBonuses",), "the bonus a Bolaia study level gives in each cavern",
    page_inputs={"StudyBolaiaBonuses": {"L": "Holes[26][t]"}},
    place=Place("The Caverns"),
)

WORKSHOP_RULES = rules_fact(
    "workshop_rules", "Holes", ("BuildCost", "SchematicsAvailable"),
    "Kaipu's schematics: their price, and how many a level of his offers",
    place=Place("The Caverns"),
)

DEN_RULES = rules_fact(
    "den_rules", "Holes", ("AmpMulti", "AmpStoneMAX"),
    "the Dawg Den's score multiplier from its amplifiers' levels, and each amplifier's most levels",
    place=Place("The Caverns"),
)

BUFF_CAVERN_RULES = rules_fact(
    "buff_cavern_rules", "Holes",
    ("HarpNewNote_Cost", "JarNewJar_Cost", "LampWishCost", "LampBonuses", "CanWeAfford_Harp", "CanWeAfford_Jar"),
    "the buff caverns' growing costs: the harp's next note, the next jar, and each wish's next wish; whether the"
    " next note and jar can be bought",
    page_inputs={"LampBonuses": {"L": "Holes[21][Math.min(11,Math.round(4+2*t))]", "infinite": "Holes[21][7]"}},
    place=Place("The Caverns"),
)

MAJIK_RULES = rules_fact("majik_rules", "Holes", ("CosmoBonusQTY",), "what each majik's level gives",
                         page_inputs={"CosmoBonusQTY": {"L": "Holes[Math.round(4+t)][i]"}},
                         place=Place("The Caverns"))
