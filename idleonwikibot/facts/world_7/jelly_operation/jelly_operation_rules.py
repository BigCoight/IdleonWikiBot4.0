"""What a Jelly Operator upgrade's level gives."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

JELLY_OPERATION_RULES = rules_fact(
    "jelly_operation_rules", "JellyOperation", ("UpgradeQTY", "VirusesAllowed", "RoidMulti"),
    "what a Jelly Operator upgrade's level gives",
    place=Place("Jelly Operation"),
)
