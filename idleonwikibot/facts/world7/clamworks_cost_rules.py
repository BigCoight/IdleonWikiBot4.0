"""A Clamworks upgrade's cost by its level and the promotion."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CLAMWORKS_COST = rules_fact(
    "clamworks_cost_rules", "Thingies", ("Clam_Cost", "Clam_PearlUpgReq"),
    "a Clamworks upgrade's cost by its level and the promotion",
    place=Place("The Clamworks"),
)
