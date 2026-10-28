"""The Dungeon ranks the game ships an icon for."""

from __future__ import annotations

from idleonwikibot.facts.world_1.dungeons.dungeon_ranks import DUNGEON_RANKS
from idleonwikibot.models.world_1.dungeons.dungeon_rank import DungeonRank
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DungeonRankFacts(Repository[DungeonRank]):
    """Ranks 1 to the ``dungeon_ranks`` code fact's highest, keyed by the rank,
    each with its icon ``Dung_Rank<rank>``. The game holds no table of ranks;
    the icons are what it ships.

    A build extracted before the fact existed holds nothing here.
    """
    place = Place("Dungeons")

    def build(self) -> None:
        found = self.fact(DUNGEON_RANKS)
        if found is None:
            return
        for rank in range(1, found.most + 1):
            self.add(str(rank), DungeonRank(rank=rank, icon=f"Dung_Rank{rank}"))
