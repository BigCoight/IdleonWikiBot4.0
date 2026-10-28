"""A Breeding upgrade's cost in DNA or its meal by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

BREEDING_COST = rules_fact(
    "breeding_cost_rule", "Breeding", ("PetUpgCostREAL",),
    "a Breeding upgrade's cost in DNA or its meal by its level",
    place=Place("Breeding"),
)
