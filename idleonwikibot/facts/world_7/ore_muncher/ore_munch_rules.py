"""An Ore Muncher food's cost and bonus by its level, and the EXP a muncher's rank takes."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

#: A muncher's rank, as the rules read it: the page's ``rank``.
RANK = "Research[19][Math.round(2*t)]"

ORE_MUNCH_RULES = rules_fact(
    "ore_munch_rules", "OreMunch",
    ("UpgBonus", "CostQTY", "TotalCostRedux", "CostReduxPerRank", "CostType", "RankREQ_forBonus", "ExpReq",
     "EXP_perHR"),
    "an Ore Muncher food's cost and bonus by its level, and what a rank needs",
    page_inputs={"CostQTY": {"L": "Research[20][Math.round(5*t+i)]"}, "ExpReq": {"rank": RANK}},
    place=Place("Ore Muncher"),
)
