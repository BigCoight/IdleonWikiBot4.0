"""The Luminous Menagerie's rules, which the game keeps in ``_customBlock_MenagerieStuff``.

Each branch is stored as the bundle writes it and run by the rule runner, on
``t`` (which list: 0 missions, 1 unlocks, 2 boosts) and ``i`` (the row)::

    Cost                mission: floor(Research[54][i] + Research[53][i] * claims)
                        unlock:  (10 + i^2) * max(1.6, 2.5 - 0.15 * i / 4)^i
                        boost:   3L + L^1.5 + (5 + i^1.5) * max(1.45, 2.25 - 0.15 * i / 4)^i
                                 * CostExponent(i)^L
    CostExponent        the growth of boost i's cost a level
    UpgUnlocked         the missions shown (t 0), and the unlocks (t 1) and
                        boosts (t 2) open at rank Menagerie[0][2]
    ShellEXPreq         the Shells the next rank takes at rank Menagerie[0][2]
    BoostQTY            boost t's bonus: Research[58][t] times its level
    LumiGainRate        the Lumi gained an hour
    OmegaArcBallChance  the chance a mob drops an Omega Arcade Ball
    PinkJellyBonus      the Pink Jellies bought, Menagerie[0][4]
    ConstBuildBONUSES   build t's bonus: [25, 15, 10, 3][t] times its level, Menagerie[0][11 + t]
    PinkJellyCosts      the Pink Jellyfish's next Shell (t 0) and next +1% Lumi (t 1), in coins
    SilverJellyCosts    the Silver Jellyfish's next Obol MISC level (t 0) and fragments level (t 1)
    RedJellyReadingMulti  the Red Jellyfish's page re-reading multiplier from the days it has kept
    ObolMISCmulti       the multiplier on all Obols' MISC bonuses, from Silver's first upgrade
    ObolAutoTrashRate   the Obol Fragments earned per auto trash, from Silver's second upgrade
    ConstBuildREQ       the Yellow Jellyfish's next build cost, from its four builds' levels added up
    SideJellyUnlocked   whether side jelly t + 1 is out: the unlock that opens each
    ScurgeUnlocked      whether the Scurgeworks is open: the unlock that opens it
    ScurgeEXP_Req       the Scurge EXP the next Scurge level takes, at level Menagerie[0][8]
    ScurgeUpg_LvREQ     the Scurge level Scurgeworks upgrade t needs
    ScurgeStartingEXP   the share of the next level's Scurge EXP a level up starts with

A claimed mission adds one claim (``Menagerie[1][i]``) and one Shell
(``Menagerie[0][1]``); a rank is reached when the Shells reach
``ShellEXPreq``, which they are spent on.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

#: The branches, by the game's key.
KEYS = ("Cost", "CostExponent", "UpgUnlocked", "ShellEXPreq", "BoostQTY", "LumiGainRate", "OmegaArcBallChance",
        "PinkJellyBonus", "ConstBuildBONUSES", "PinkJellyCosts", "SilverJellyCosts", "RedJellyReadingMulti",
        "ObolMISCmulti", "ObolAutoTrashRate", "ConstBuildREQ", "SideJellyUnlocked",
        "ScurgeUnlocked", "ScurgeEXP_Req", "ScurgeUpg_LvREQ", "ScurgeStartingEXP", "ScurgeEXPgain")

MENAGERIE_RULES = rules_fact(
    "menagerie_rules", "MenagerieStuff", KEYS,
    "the Luminous Menagerie's mission requirements, unlock and boost costs, rank gates, Shells a rank and Lumi rate",
    place=Place("Luminous Menagerie"),
)


#: The Menagerie's upgrade doublers, by the game's key: how many a player owns
#: (``<Feature>DoublersOwned``, a boost's quantity) and how many are left
#: (``<Feature>DoublersLEFT``, the owned less the save list of doubled upgrades); and the
#: Organic Labels and Black Stars owned, whose counts left are other blocks' branches.
DOUBLER_KEYS = ("MineheadDoublersOwned", "MineheadDoublersLEFT", "SushiDoublersOwned", "SushiDoublersLEFT",
                "JellyOpDoublersOwned", "JellyOpDoublersLEFT", "OrganicLabelOwned", "BlackStarsOwned")

MENAGERIE_DOUBLER_RULES = rules_fact(
    "menagerie_doubler_rules", "MenagerieStuff", DOUBLER_KEYS,
    "the Menagerie's upgrade doublers: the boost each is counted from and the save list of upgrades doubled",
    place=Place("Luminous Menagerie"),
)
