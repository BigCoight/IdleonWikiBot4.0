"""What a Minehead upgrade's level gives, as its screen reads it."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

MINEHEAD_SCREEN_RULES = rules_fact(
    "minehead_screen_rules", "Minehead", ("UpgradeQTY", "BluecrownMulti", "JackpotOdds", "JackpotTiles"),
    "what a Minehead upgrade's level gives, as its screen reads it",
    place=Place("Minehead"),
)
