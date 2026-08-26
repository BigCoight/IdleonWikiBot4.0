"""Pet arena battles."""

from __future__ import annotations

from idleonwikibot.models.world4.territory_enemy import TerritoryEnemy
from idleonwikibot.models.world4.territory_fight import InfiniteTerritory, TerritoryFight
from idleonwikibot.repos.base import Repository

#: Four columns per enemy. The row has space for five, but the last two are the
#: game's own unfilled template -- `Mob4 / HP2 / A / B` -- in every row of both
#: sections. Reading them would invent two enemies per battle, so the groups are
#: taken only while the health column is a real number.
ENEMY_WIDTH = 4
MAX_ENEMIES = 5


def _enemies(row: list[str], start: int) -> list[TerritoryEnemy]:
    found: list[TerritoryEnemy] = []
    for slot in range(MAX_ENEMIES):
        at = start + slot * ENEMY_WIDTH
        group = row[at : at + ENEMY_WIDTH]
        if len(group) < ENEMY_WIDTH:
            break
        try:
            float(group[1])
        except ValueError:
            break
        found.append(TerritoryEnemy.from_row(group))
    return found


class TerritoryFightRepo(Repository[TerritoryFight]):
    sections = ("TerritoryInfo",)
    category = "Worlds/4"

    #: The battle's own details come first; enemies start after them.
    ENEMY_START = 8

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                fight = TerritoryFight(
                    image=row[0],
                    trek_req=row[1],
                    fight_power=row[2],
                    enemy_attack=row[3],
                    battle_name=row[4],
                    enemies=_enemies(row, self.ENEMY_START),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"TerritoryInfo row {index}: {error}")
                continue
            self.add(fight.battle_name, fight)


class InfiniteTerritoryRepo(Repository[InfiniteTerritory]):
    """The endless arena: waves of five enemies, nothing else in the row."""

    sections = ("TerritoryINF",)
    category = "Worlds/4"

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                wave = InfiniteTerritory(enemies=_enemies(row, 0))
            except (ValueError, IndexError) as error:
                self.version.problem(f"TerritoryINF row {index}: {error}")
                continue
            self.add(str(index), wave)
