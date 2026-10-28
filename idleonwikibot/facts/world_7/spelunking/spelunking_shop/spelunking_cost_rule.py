"""A spelunking shop upgrade's cost by its level and place."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

SPELUNKING_COST = rules_fact(
    "spelunking_cost_rule", "Spelunk", ("ShopUpgCost",),
    "a spelunking shop upgrade's cost by its level and place",
    place=Place("Spelunking", "Spelunking Shop"),
)
