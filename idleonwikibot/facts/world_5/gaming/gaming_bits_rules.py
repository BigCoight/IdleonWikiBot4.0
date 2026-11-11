"""The multipliers of a sprout's Bits that the game reads from a save value, as ``GamingStatType`` computes them.

    SproutValueNonPlantMulti   the whole product, from which the factors reading one save slot are taken
    RatBitMulti                King Rat of Olde's crowns found
    LogBookBitBonus            the sprout species discovered
    GamingPOINGmulti           the POiNG high score
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

GAMING_BITS_RULES = rules_fact(
    "gaming_bits_rules", "GamingStatType",
    ("SproutValueNonPlantMulti", "RatBitMulti", "LogBookBitBonus", "GamingPOINGmulti"),
    "the Bits multiplier of a sprout and the multipliers of it read from King Rat's crowns, the log book and the POiNG score",
    place=Place("Gaming"),
)
