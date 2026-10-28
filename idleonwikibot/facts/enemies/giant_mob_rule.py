"""The chance a giant monster spawns by giants spawned."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

GIANT_MOB = rules_fact(
    "giant_mob_rule", "ArbitraryCode", ("GiantMob",),
    "the chance a giant monster spawns by giants spawned",
    place=Place("Enemies"),
)
