"""An Ore Muncher food's cost and bonus by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

ORE_MUNCH_RULES = rules_fact(
    "ore_munch_rules", "OreMunch",
    ("UpgBonus", "CostQTY", "TotalCostRedux", "CostReduxPerRank", "CostType", "RankREQ_forBonus", "ExpReq",
     "EXP_perHR"),
    "an Ore Muncher food's cost and bonus by its level, and what a rank needs",
    page_inputs={"CostQTY": {"L": "Research[20][Math.round(5*t+i)]"}},
    place=Place("Ore Muncher"),
)
