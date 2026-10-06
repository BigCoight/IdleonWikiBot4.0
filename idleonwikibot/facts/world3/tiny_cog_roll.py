"""How a new Tiny Cog's tier and kind are rolled, from the daily handout.

Each day the game fills an empty tiny slot with a cog it rolls::

    tier = Math.floor(Math.min(2, Math.random() + (ResearchStuff("Grid_Bonus", 69) + JellyOperation("RoG_BonusQTY", 29)) / 100))
    for (d = 0; 9 > d && .5 > Math.random(); d++) tier += 1
    CogOrder[slot] = "CogSm" + Number2Letter[randomInt(0, 2)] + Math.max(0, Math.min(9, tier))

so the tier starts at 0 (a bonus can lift it, to at most ``startCap``), climbs
one step at a time while a draw falls under ``climbChance``, at most ``climbs``
times, and stops at ``tierCap``. Its kind is one of ``kinds`` letters, each as
likely. The tier digit is the game's T1 to T10, less one.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.world3.tiny_cog_roll import TinyCogRoll

NUMBER = r"\d*\.?\d+"
ROLL = re.compile(
    rf"Math\.floor\(Math\.min\((\d+),c\.randomFloat\(\)\+\(m\._customBlock_ResearchStuff\(\"Grid_Bonus\",(\d+),0\)"
    rf"\+q\._customBlock_JellyOperation\(\"RoG_BonusQTY\",(\d+),0\)\)/100\)\),[^;]{{0,80}}?d=0;(\d+)>d&&\(_=d\+\+,({NUMBER})>c\.randomFloat\(\)\);\)"
    rf".{{0,200}}?\"CogSm\"\+h\.string\(a\.engine\.getGameAttribute\(\"Number2Letter\"\)\[c\.randomInt\(0,(\d+)\)\]\)"
    rf"\+Math\.max\(0,Math\.min\((\d+),",
    re.S,
)


def read_tiny_cog_roll(root: Node, source: bytes) -> Record:
    """``{"startCap", "gridBonus", "jellyBonus", "climbs", "climbChance", "kinds", "tierCap"}``.

    Raises:
        FactNotFound: If the roll is not found once.
    """
    found = set(ROLL.findall(source.decode("utf-8", "replace")))
    if len(found) != 1:
        raise FactNotFound(f"the Tiny Cog roll is written {len(found)} ways, not one")
    start_cap, grid, jelly, climbs, chance, last_kind, tier_cap = found.pop()
    return {"startCap": int(start_cap), "gridBonus": int(grid), "jellyBonus": int(jelly),
            "climbs": int(climbs), "climbChance": float(chance), "kinds": int(last_kind) + 1, "tierCap": int(tier_cap)}


TINY_COG_ROLL = Fact(
    name="tiny_cog_roll",
    at=WHOLE_FILE,
    about="how a new Tiny Cog's tier and kind are rolled",
    read=read_tiny_cog_roll,
    gives=TinyCogRoll,
    publish=OneRow("tiny_cogs", category="Worlds/3"),
)
