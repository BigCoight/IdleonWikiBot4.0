"""A Compass upgrade's cost by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

COMPASS_COST = rules_fact(
    "compass_cost_rule", "Windwalker", ("CompassUpgCost",),
    "a Compass upgrade's cost by its level",
    place=Place("Compass"),
)
