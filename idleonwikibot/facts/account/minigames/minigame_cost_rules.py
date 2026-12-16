"""A Hoops or Darts upgrade's cost in points by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

MINIGAME_COSTS = rules_fact(
    "minigame_cost_rules", "Thingies", ("HoopsUpgCost", "DartsUpgCost"),
    "a Hoops or Darts upgrade's cost in points by its level",
    page_inputs={
        "HoopsUpgCost": {"L": "OptionsListAccount[Math.round(419+t)]"},
        "DartsUpgCost": {"L": "OptionsListAccount[Math.round(435+t)]"},
    },
    place=Place("Minigames"),
)
