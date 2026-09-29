"""The endless pet arena."""

from __future__ import annotations

from idleonwikibot.models.world4.breeding_infinite_territory import (
    BreedingInfiniteTerritory,
)
from idleonwikibot.models.world4.breeding_territory_enemy import enemies_from_row
from idleonwikibot.repos.base import Repository

#: The column after the five enemy groups.
X1 = 20

#: How the game marks an enemy slot that holds no enemy. The arena draws an
#: enemy only when its id does not begin with this.
EMPTY_SLOT = "Mob"


class BreedingInfiniteTerritoryRepo(Repository[BreedingInfiniteTerritory]):
    """The endless arena: waves of up to five enemies.

    Keyed by position rather than by name, because a wave has no name -- and the
    position is what the game indexes into.

    **An id beginning `Mob` is an empty slot, whatever its health column
    holds.** Most empty slots carry the template's `HP2` and are already
    stopped at by :func:`enemies_from_row`; wave 2's third slot is `Mob3` with a
    numeric health, and reading it as an enemy puts a monster in the wave that
    the arena never draws.
    """

    sections = ("TerritoryINF",)
    category = "Worlds/4"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                enemies = [
                    enemy
                    for enemy in enemies_from_row(row, 0)
                    if not str(enemy.id).startswith(EMPTY_SLOT)
                ]
                wave = BreedingInfiniteTerritory(enemies=enemies, unread_column_20=row[X1])
            except (ValueError, IndexError) as error:
                self.version.problem(f"TerritoryINF row {index}: {error}")
                continue
            self.add(str(index), wave)
