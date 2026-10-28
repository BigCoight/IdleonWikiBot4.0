"""A Rift level's monster, health and task, and the level each Rift bonus opens at."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

RIFT_RULES = rules_fact(
    "rift_rules", "RiftStuff", ("Mob", "mobHP", "Task", "riftBonus"),
    "a Rift level's monster, health and task, and the level each Rift bonus opens at",
    place=Place("Rift"),
)
