"""A Ninja Knowledge upgrade's cost by its level and position."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

SNEAKING_COST = rules_fact(
    "sneaking_cost_rule", "Ninja", ("JadeUpgCost",),
    "a Ninja Knowledge upgrade's cost by its level and position",
    place=Place("Sneaking"),
)
