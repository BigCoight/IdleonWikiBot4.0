"""A coral's and a Coral Kid upgrade's cost by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CORAL_COSTS = rules_fact(
    "coral_cost_rules", "Thingies", ("ReefCost", "CoralKidUpgCost"),
    "a coral's and a Coral Kid upgrade's cost by its level",
    place=Place("Coral Reef"),
)
