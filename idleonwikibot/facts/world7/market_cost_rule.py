"""A Day or Night Market upgrade's cost by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

MARKET_COST = rules_fact(
    "market_cost_rule", "FarmingStuffs", ("MarketCostQTY",),
    "a Day or Night Market upgrade's cost by its level",
    place=Place("Farming", "Farming Market"),
)
