"""A Royal Armory upgrade's cost by its level and shelf."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ARMORY_COST = rules_fact(
    "armory_cost_rule", "RoyalG", ("ArmoryUpgCost",),
    "a Royal Armory upgrade's cost by its level and shelf",
    place=Place("Royal Armory"),
)
