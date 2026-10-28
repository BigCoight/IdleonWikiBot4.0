"""A compass upgrade's bonus by its level."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

COMPASS_BONUS_RULE = rules_fact(
    "compass_bonus_rule", "Windwalker", ("CompassBonus",),
    "a compass upgrade's bonus by its level",
    place=Place("Compass"),
)
