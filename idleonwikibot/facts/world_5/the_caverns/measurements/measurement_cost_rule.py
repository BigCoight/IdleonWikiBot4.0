"""A Caverns measurement's cost by its level and position."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

MEASUREMENT_COST = rules_fact(
    "measurement_cost_rule", "Holes", ("MeasurementCost",),
    "a Caverns measurement's cost by its level and position",
    page_inputs={"MeasurementCost": {"L": "Holes[22][t]"}},
    place=Place("The Caverns", "Measurements"),
)
