"""A salt rank's power cap, cost multiplier and power per cycle."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

REFINERY_RULES = rules_fact(
    "refinery_rules", "Refinery", ("PowerCAP", "CostsMulti", "PowerPerCycle"),
    "a salt rank's power cap, cost multiplier and power per cycle",
    place=Place("Construction"),
)
