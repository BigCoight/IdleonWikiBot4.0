"""A Sushi Station upgrade's cost by its level and place."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

SUSHI_COST = rules_fact(
    "sushi_cost_rule", "SushiStuff", ("UpgCost",),
    "a Sushi Station upgrade's cost by its level and place",
    place=Place("Sushi Station"),
)
