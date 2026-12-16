"""A Fountain or Cove upgrade's cost by its level, and a Fountain upgrade's Marble cost by its marble level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

CAVERNS_SHOP_COSTS = rules_fact(
    "caverns_shop_cost_rules", "Holes2", ("Cost_FountainUPG", "Cglunko_upgCost", "Fount_MarbleizeCost"),
    "a Fountain or Cove upgrade's cost by its level, and a Fountain upgrade's Marble cost by its marble level",
    page_inputs={"Cost_FountainUPG": {"L": "Holes[31][t][i]"},
                 "Cglunko_upgCost": {"L": "OptionsListAccount[Math.round(630+t)]"},
                 "Fount_MarbleizeCost": {"L": "Holes[32][t][i]"}},
    place=Place("The Caverns"),
)
