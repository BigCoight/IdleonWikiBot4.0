"""A Palette colour's chance to level up by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

PALETTE_LEVEL_UP = rules_fact(
    "palette_level_up_rule", "GamingStatType", ("LVupChance",),
    "a Palette colour's chance to level up by its level",
    place=Place("Gaming", "Gaming Palette"),
)
