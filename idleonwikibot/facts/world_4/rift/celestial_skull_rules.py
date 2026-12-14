"""What each Celestial Skull asks: the Deathnote kills, the Crystal Skulls to find and their drop odds."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

#: What a page sets: the Celestial Skulls claimed so far, which every rule reads.
CLAIMED = "skullsClaimed"
SLOT = "OptionsListAccount[670]"
RULES = ("Celestial_KillsREQ", "Celestial_SkullsReq", "Celestial_SkullDR")

CELESTIAL_SKULL_RULES = rules_fact(
    "celestial_skull_rules", "Stuff2", RULES,
    "the Deathnote kills, the Crystal Skulls to find and their drop odds each Celestial Skull asks, "
    "by the skulls already claimed",
    {rule: {CLAIMED: SLOT} for rule in RULES},
    place=Place("Rift"),
)
