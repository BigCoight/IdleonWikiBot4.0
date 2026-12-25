"""The Royal Guardian's statue odds, flairs, outposts and Command Rank units."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ROYAL_GUARDIAN_RULES = rules_fact(
    "royal_guardian_rules",
    "RoyalG",
    (
        "StatueUpgOdds",
        "Statue_Cost",
        "StatueBon",
        "SF_unlocked",
        "SF_maxLV",
        "SF_costo",
        "SF_bonus",
        "StatueEXPmulti",
        "HasOutpost",
        "MapWorldsUnlocked",
        "OutpostKillsReq",
        "PassiveUnitsz",
    ),
    "the Royal Guardian's statue odds, flairs, outposts and Command Rank units",
    page_inputs={"StatueUpgOdds": {"L": "RoyalG[0][t]"}},
    place=(Place("Royal Statues"), Place("Royal Armory")),
)
