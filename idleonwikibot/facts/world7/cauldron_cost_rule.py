"""A cauldron upgrade's or Liquid Shop purchase's cost."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CAULDRON_COSTS = rules_fact(
    "cauldron_cost_rule", "CauldronStats", ("CauldronCosts",),
    "a cauldron upgrade's or Liquid Shop purchase's cost",
    place=Place("Alchemy"),
)
