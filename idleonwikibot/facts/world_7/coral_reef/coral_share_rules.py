"""The Grind Time levels a day gives, which Brain Coral's level adds to."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CORAL_SHARE_RULES = rules_fact(
    "coral_share_rules", "Thingies", ("GrindTimeDaily",),
    "the Grind Time levels a day gives, which Brain Coral's level adds to",
    place=Place("Coral Reef"),
)
