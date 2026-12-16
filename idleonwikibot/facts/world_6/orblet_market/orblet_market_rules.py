"""What an Orblet Shop level costs and what it gives."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ORBLET_MARKET_RULES = rules_fact(
    "orblet_market_rules",
    "Thingies",
    ("OrbletMarketCost", "OrbletMarketBonus"),
    "what an Orblet Shop level costs and what it gives",
    page_inputs={"OrbletMarketCost": {"L": "RoyalG[23][t]"}},
    place=Place("Orblet Market"),
)
