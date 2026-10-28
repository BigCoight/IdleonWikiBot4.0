"""A captain or ship slot's cost, and the frame a ship's level draws."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

SAILING_RULES = rules_fact(
    "sailing_rules", "Sailing", ("NewCaptBoatSlot", "BoatFrame"),
    "a captain or ship slot's cost, and the frame a ship's level draws",
    place=Place("Sailing"),
)
