"""What each monster drops."""

from __future__ import annotations

from idleonwikibot.models.enemy.drop import Drop
from idleonwikibot.models.enemy.enemy_table import EnemyTable
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.enemy.drop_table_repo import drop_from_row
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.overrides import drop_inserts


class MonsterDropRepo(Repository[EnemyTable]):
    """``MonsterDrops``, plus the eight drops the engine splices onto monsters.

    Those eight are the two boss crystals at all three difficulties and the two
    DNA guns. **All three difficulties drop the crystal**: the engine picks the
    monster by difficulty first and splices afterwards, so attaching each
    crystal to the easiest difficulty alone carries four of the eight.
    """

    sections = ("MonsterDrops",)
    category = "Enemies"
    names_from = NameSource.MONSTER

    def build(self) -> None:
        tables: dict[str, EnemyTable] = {}
        for monster, rows in self.section().items():
            drops = []
            for index, row in enumerate(rows):
                try:
                    drops.append(drop_from_row(row))
                except ValueError as error:
                    self.version.problem(f"MonsterDrops[{monster}][{index}]: {error}")
            table = EnemyTable(monster=monster, drops=drops)
            tables[monster] = table
            self.add(monster, table)
        self._insert_missing(tables)

    def _insert_missing(self, tables: dict[str, EnemyTable]) -> None:
        """Add the drops the engine splices on after load.

        The crystals are guaranteed and go to the front, where a player sees
        them; the two recipes go second from the end, which is where the engine
        splices them.
        """
        for insert in drop_inserts():
            if not insert.monster:
                continue
            table = tables.get(insert.monster)
            if table is None:
                self.version.problem(
                    f"overrides/tables/drop_inserts.toml adds {insert.item!r} to "
                    f"{insert.monster!r}, which MonsterDrops does not have"
                )
                continue
            drop = Drop.of(
                item=insert.item,
                chance=insert.chance,
                quantity=insert.quantity,
                quest_link=insert.condition or None,
            )
            if insert.chance >= 1:
                table.drops.insert(0, drop)
            else:
                table.drops.insert(max(len(table.drops) - 1, 0), drop)
