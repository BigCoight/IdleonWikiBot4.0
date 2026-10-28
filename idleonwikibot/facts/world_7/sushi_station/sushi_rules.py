"""A sushi's knowledge bonus by its knowledge level, and what an upgrade's level gives.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

#: Every table rule, in the order the facts pass writes them.
SUSHI_RULES = rules_fact(
    "sushi_rules", "SushiStuff",
    ("KnowledgeBonusSpecific", "UpgradeQTY", "MaxCookTier", "SlotEffect", "SaffronHRS",
     "KnowledgeXP_base", "FireplaceEffect"),
    "a sushi's knowledge bonus by its knowledge level, and what an upgrade's level gives",
    place=Place("Sushi Station"),
)
