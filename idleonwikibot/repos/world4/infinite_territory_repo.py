"""The endless pet arena."""

from __future__ import annotations

from idleonwikibot.models.world4.infinite_territory import InfiniteTerritory
from idleonwikibot.models.world4.territory_enemy import enemies_from_row
from idleonwikibot.repos.base import Repository


class InfiniteTerritoryRepo(Repository[InfiniteTerritory]):
    """The endless arena: waves of five enemies, nothing else in the row.

    Keyed by position rather than by name, because a wave has no name -- and the
    position is what the game indexes into.
    """

    sections = ("TerritoryINF",)
    category = "Worlds/4"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                wave = InfiniteTerritory(enemies=enemies_from_row(row, 0))
            except (ValueError, IndexError) as error:
                self.version.problem(f"TerritoryINF row {index}: {error}")
                continue
            self.add(str(index), wave)
