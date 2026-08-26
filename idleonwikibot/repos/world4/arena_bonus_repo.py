"""The Arena's wave-rank bonuses."""

from __future__ import annotations

from idleonwikibot.models.world4.arena_bonus import ArenaBonus
from idleonwikibot.repos.base import Repository


class ArenaBonusRepo(Repository[ArenaBonus]):
    """`LabMainBonusDESC`, keyed by rank.

    Shares a section family with `LabBonusRepo` but not a section: the lab reads
    `LabMainBonus`, this reads the parallel `...DESC` list. Keyed by the number
    rather than by the text, because two ranks may describe the same bonus at
    different sizes and the number is what the game indexes.
    """

    sections = ("LabMainBonusDESC",)
    category = "Worlds/4"

    def build(self) -> None:
        for rank, description in enumerate(self.section()):
            self.add(str(rank), ArenaBonus(rank=rank, description=str(description)))
