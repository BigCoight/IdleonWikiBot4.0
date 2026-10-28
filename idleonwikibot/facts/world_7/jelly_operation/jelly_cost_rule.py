"""A Jelly Operator upgrade's cost by its level and place."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

JELLY_COST = rules_fact(
    "jelly_cost_rule", "JellyOperation", ("UpgCost",),
    "a Jelly Operator upgrade's cost by its level and place",
    place=Place("Jelly Operation"),
)
