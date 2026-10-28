"""Dungeon drop rates by party size, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_1.dungeons.dungeon_party_rule import DUNGEON_PARTY
from idleonwikibot.models.world_1.dungeons.dungeon_party_drop import DungeonPartyDrop
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

RULE = "DropRate_Adjust"

#: The party sizes the table holds: the wiki's range.
SIZES = bot_parameter(range(1, 11), why="an argument or range the bot chooses when it runs the game's rule or samples a table")


class DungeonPartyDropFacts(Repository[DungeonPartyDrop]):
    """``DungeonStat("DropRate_Adjust")`` per party size, keyed by the size.

    The rule reads the size as ``DungeonStat("PartySize")``, the length of the
    party list.
    """
    place = Place("Dungeons")

    def build(self) -> None:
        rules = self.rules(DUNGEON_PARTY)
        if rules is None:
            return
        for size in SIZES:
            try:
                multiplier = rules[RULE].run(bindings={'DungeonStat("PartySize")': size})
            except RuleRefused as error:
                self.refused(f"{DUNGEON_PARTY.name}", error)
                return
            self.add(str(size), DungeonPartyDrop(size=size, drop_rate_multiplier=multiplier))
