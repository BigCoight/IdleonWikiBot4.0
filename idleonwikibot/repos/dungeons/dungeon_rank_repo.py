"""The Dungeon ranks the game ships an icon for."""

from __future__ import annotations

from idleonwikibot.models.dungeons.dungeon_rank import DungeonRank
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact


class DungeonRankRepo(Repository[DungeonRank]):
    """Ranks 1 to the ``dungeon_ranks`` code fact's highest, keyed by the rank,
    each with its icon ``Dung_Rank<rank>``. The game holds no table of ranks;
    the icons are what it ships.

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Dungeons"

    def build(self) -> None:
        found = code_fact(self, "dungeon_ranks")
        if found is None:
            return
        for rank in range(1, found["most"] + 1):
            self.add(str(rank), DungeonRank(rank=rank, icon=f"Dung_Rank{rank}"))
