"""A gem shop purchase's price by how many were bought."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import ExpressionRule, RuleSet
from idleonwikibot.repos._core.places import Place

GEM_COST = Fact(
    name="gem_cost_rule",
    at=WHOLE_FILE,
    about="a gem shop purchase's price by how many were bought",
    read=RuleSet({
        "GemCost": ExpressionRule(
            "a gem purchase's price",
            (("Math", ".", "round", "("), ("GemItemsPurchased",), ("_PurchaseInfoList", "[", "4"),
             ("_PurchaseInfoList", "[", "7"), ("_PurchaseInfoList", "[", "3")),
        ),
    }),
    gives=Rules,
    place=Place("Gem Shop"),
)
