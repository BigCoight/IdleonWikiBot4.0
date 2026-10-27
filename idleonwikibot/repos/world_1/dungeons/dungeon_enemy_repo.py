"""Dungeon monsters."""

from __future__ import annotations

from idleonwikibot.models.world_1.dungeons.dungeon_enemy import DungeonEnemy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place

#: Columns of a `DungMobs` row.
HEALTH, DAMAGE, CREDIT1, CREDIT2, CARD_VALUE, COINS, ITEM_CHANCE, CARD_CHANCE = range(8)


class DungeonEnemyRepo(Repository[DungeonEnemy]):
    """The 49 dungeon monsters, keyed by internal name.

    Named `DungeonEnemyRepo` rather than the fork's `DungEnemyRepo`, matching
    `DungeonItemRepo` and `DungeonEnhancementRepo`; the rename is recorded in
    `overrides/names/port_map.toml` and evidenced by the shared `DungMobs` section.
    """

    sections = ("DungMobs",)
    place = Place("Dungeons")
    names_from = NameSource.MONSTER

    def build(self) -> None:
        for name, row in self.section().items():
            if len(row) != CARD_CHANCE + 1:
                self.version.problem(
                    f"DungMobs[{name}] has {len(row)} column(s), expected "
                    f"{CARD_CHANCE + 1}"
                )
                continue
            try:
                enemy = DungeonEnemy(
                    internal_name=name,
                    health=row[HEALTH],
                    damage=row[DAMAGE],
                    credit1_dr=row[CREDIT1],
                    credit2_dr=row[CREDIT2],
                    card_value=row[CARD_VALUE],
                    coins=row[COINS],
                    item_drop_chance=row[ITEM_CHANCE],
                    card_drop_chance=row[CARD_CHANCE],
                )
            except ValueError as error:
                self.version.problem(f"DungMobs[{name}]: {error}")
                continue
            self.add(name, enemy)
