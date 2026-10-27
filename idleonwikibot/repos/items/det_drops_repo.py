"""Everything that drops each item."""

from __future__ import annotations

from idleonwikibot.models.items.det_drops import DetDrop, DetDrops
from idleonwikibot.models.items.drop_route import DropRoute
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import ignored_enemies
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.items.item_source_repo import rolled_chance


class DetDropsRepo(Repository[DetDrops]):
    """Item -> every monster that drops it, keyed by the item's internal name.

    Two routes in. A monster's own list gives its drops directly; a shared drop
    table gives them once removed, so the table's chance and the monster's
    chance of reaching the table are multiplied together.

    A source is only recorded if it is a monster the game actually defines and
    is not in `ignored_enemies` -- the dungeon copies, the training dummies, the
    card-only entries. Without that filter an item would list the forge and a
    cactus among the things that drop it.

    The fork's name is kept. `overrides/names/port_map.toml` will only accept a rename
    evidenced by a section both repositories read, and this repository has none:
    it is built entirely from other repositories.
    """

    place = Place("Items")
    ts_keyed = True
    names_from = NameSource.ITEM

    monsters: MonsterRepo
    tables: DropTableRepo
    enemies: MonsterDropRepo
    sub_tables: DropTableSourceRepo

    def build(self) -> None:
        gathered: dict[str, DetDrops] = {}
        self._read_tables(gathered)
        self._read_monsters(gathered)
        for item, drops in gathered.items():
            self.add(item, drops)

    def _is_source(self, name: str) -> bool:
        return name not in ignored_enemies() and self.monsters.contains(name)

    def _read_tables(self, gathered: dict[str, DetDrops]) -> None:
        for name, table in self.tables.items():
            sources = self.sub_tables.get(name)
            if sources is None:
                continue
            for drop in table.drops:
                for source in sources.sources:
                    if not self._is_source(source.name):
                        continue
                    self._record(
                        gathered,
                        drop.item,
                        source.name,
                        DropRoute.SharedTable,
                        float(source.chance)
                        * rolled_chance(float(drop.chance), float(source.rolls)),
                        # The item's own quantity: `source.rolls` counts rolls
                        # of the table, not copies of what falls out of it.
                        float(drop.quantity),
                        table=str(source.through) or name,
                        rolls=float(source.rolls),
                    )

    def _read_monsters(self, gathered: dict[str, DetDrops]) -> None:
        for monster, table in self.enemies.items():
            if not self._is_source(monster):
                continue
            for drop in table.drops:
                self._record(
                    gathered,
                    drop.item,
                    monster,
                    DropRoute.Direct,
                    float(drop.chance),
                    float(drop.quantity),
                )

    @staticmethod
    def _record(
        gathered: dict[str, DetDrops],
        item: str,
        source: str,
        route: DropRoute,
        chance: float,
        quantity: float,
        table: str = "",
        rolls: float | None = None,
    ) -> None:
        entry = gathered.get(item)
        if entry is None:
            entry = DetDrops(item=item, sources=[])
            gathered[item] = entry
        entry.sources.append(
            DetDrop(
                source=source,
                route=route,
                chance=chance,
                quantity=quantity,
                table=table,
                rolls=rolls,
            )
        )
