"""Dungeon drop rates by party size, run from the game's own rule."""

from __future__ import annotations

from idleonwikibot.models.dungeons.dungeon_party_drop import DungeonPartyDrop
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

FACT, RULE = "dungeon_party_rule", "DropRate_Adjust"

#: The party sizes the table holds: the wiki's range.
SIZES = range(1, 11)


class DungeonPartyDropRepo(Repository[DungeonPartyDrop]):
    """``DungeonStat("DropRate_Adjust")`` per party size, keyed by the size.

    The rule reads the size as ``DungeonStat("PartySize")``, the length of the
    party list.
    """

    sections = (FACTS,)
    category = "Dungeon"

    def build(self) -> None:
        rules = game_rules(self, FACT)
        if rules is None:
            return
        for size in SIZES:
            try:
                multiplier = rules[RULE].run(bindings={'DungeonStat("PartySize")': size})
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            self.add(str(size), DungeonPartyDrop(size=size, drop_rate_multiplier=multiplier))
