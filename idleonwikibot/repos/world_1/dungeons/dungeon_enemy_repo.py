"""Dungeon monsters."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Figures
from idleonwikibot.models.world_1.dungeons.dungeon_enemy import DungeonEnemy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place


class DungeonEnemyRepo(Repository[DungeonEnemy]):
    """The 49 dungeon monsters, keyed by internal name.

    Named `DungeonEnemyRepo` rather than the fork's `DungEnemyRepo`, matching
    `DungeonItemRepo` and `DungeonEnhancementRepo`; the rename is recorded in
    `overrides/names/port_map.toml` and evidenced by the shared `DungMobs` section.
    """

    mobs = KeyedSection(Figures, "DungMobs")
    place = Place("Dungeons")
    names_from = NameSource.MONSTER

    def build(self) -> None:
        for name, mob in self.mobs.items():
            row = mob.values
            if len(row) != DungeonEnemy.expected_width():
                self.version.problem(
                    f"DungMobs[{name}] has {len(row)} column(s), expected "
                    f"{DungeonEnemy.expected_width()}"
                )
                continue
            try:
                enemy = DungeonEnemy.from_row(row, internal_name=name)
            except ValueError as error:
                self.version.problem(f"DungMobs[{name}]: {error}")
                continue
            self.add(name, enemy)
