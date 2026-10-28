"""A Minehead upgrade's cost by its level and place."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

MINEHEAD_COST = rules_fact(
    "minehead_cost_rule", "Minehead", ("UpgCost",),
    "a Minehead upgrade's cost by its level and place",
    place=Place("Minehead"),
)
