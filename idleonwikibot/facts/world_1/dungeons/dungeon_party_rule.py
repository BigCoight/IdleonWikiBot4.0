"""The dungeon drop rate by party size."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

DUNGEON_PARTY = rules_fact(
    "dungeon_party_rule", "DungeonStat", ("DropRate_Adjust",),
    "the dungeon drop rate by party size",
    place=Place("Dungeons"),
)
