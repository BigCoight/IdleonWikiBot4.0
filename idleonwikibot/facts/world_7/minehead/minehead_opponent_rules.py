"""A Depth Charge opponent's hit points and depth charges by its place in the fight order.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

MINEHEAD_OPPONENT_RULES = rules_fact(
    "minehead_opponent_rules", "Minehead", ("MaxHP_Opp", "Mines_Opp"),
    "a Depth Charge opponent's hit points and depth charges by its place in the fight order",
    place=Place("Minehead"),
)
