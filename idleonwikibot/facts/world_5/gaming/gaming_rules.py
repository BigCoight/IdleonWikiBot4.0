"""The evolutions each Elegant Seashell rank needs, and each Fertilizer upgrade's cost and effect by level.
"""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

GAMING_RULES = rules_fact(
    "gaming_rules", "GamingStatType",
    ("ShellRankREQ", "FertilizerUpgCosts", "SproutValueBase", "SproutGrowthTime", "SproutCapacity"),
    "the evolutions each Elegant Seashell rank needs, and each Fertilizer upgrade's "
    "cost and effect by level",
    place=Place("Gaming"),
)
