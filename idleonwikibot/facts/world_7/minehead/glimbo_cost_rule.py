"""The materials Glimbo's next trade of a kind takes, by the trades of it made."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

GLIMBO_COST = rules_fact(
    "glimbo_cost_rule", "Minehead", ("Glimbo_Cost",),
    "the materials Glimbo's next trade of a kind takes, by the trades of it made",
    page_inputs={"Glimbo_Cost": {"L": "Research[12][t]"}},
    place=Place("Minehead"),
)
