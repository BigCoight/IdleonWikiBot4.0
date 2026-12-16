"""An arcade bonus's cost in balls by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ARCADE_COST = rules_fact(
    "arcade_cost_rule", "DungeonCalc", ("ArcadeCost",),
    "an arcade bonus's cost in balls by its level",
    page_inputs={"ArcadeCost": {"L": "ArcadeUpg[t]", "stamp": 'StampBonusOfTypeX("GoldBallz")'}},
    place=Place("Arcade"),
)
