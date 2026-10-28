"""A Bubba upgrade's cost by its level and position."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

BUBBA_COST = rules_fact(
    "bubba_cost_rule", "Bubbastuff", ("UpgCost",),
    "a Bubba upgrade's cost by its level and position",
    place=Place("Bubba"),
)
