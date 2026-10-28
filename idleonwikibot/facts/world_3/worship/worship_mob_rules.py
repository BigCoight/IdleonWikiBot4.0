"""A Worship enemy's health multiplier by its size and rank."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

WORSHIP_MOB_RULES = rules_fact(
    "worship_mob_rules", "2inputs", ("WorshipMobHpMulti",),
    "a Worship enemy's health multiplier by its size and rank",
    place=Place("Worship"),
)
