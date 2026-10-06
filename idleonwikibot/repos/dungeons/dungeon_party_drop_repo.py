"""Dungeon drop rates by party size, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.facts.rules import RuleRefused
from idleonwikibot.facts.world7.table_rules import DUNGEON_PARTY
from idleonwikibot.models.dungeons.dungeon_party_drop import DungeonPartyDrop
from idleonwikibot.repos.base import Repository

FACT, RULE = "dungeon_party_rule", "DropRate_Adjust"

#: The party sizes the table holds: the wiki's range.
SIZES = range(1, 11)


class DungeonPartyDropRepo(Repository[DungeonPartyDrop]):
    """``DungeonStat("DropRate_Adjust")`` per party size, keyed by the size.

    The rule reads the size as ``DungeonStat("PartySize")``, the length of the
    party list.
    """
    category = "Dungeon"

    def build(self) -> None:
        rules = self.rules(DUNGEON_PARTY)
        if rules is None:
            return
        for size in SIZES:
            try:
                multiplier = rules[RULE].run(bindings={'DungeonStat("PartySize")': size})
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            self.add(str(size), DungeonPartyDrop(size=size, drop_rate_multiplier=multiplier))
