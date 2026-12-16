"""What the Resource Fund's investments add to each bonus line."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

RESOURCE_FUND_RULES = rules_fact(
    "resource_fund_rules", "Stuff2", ("ResFund_Bonuses", "ResFund_BonTOT"),
    "what the Resource Fund's bought investments add to each bonus line",
    place=Place("Resource Fund"),
)
