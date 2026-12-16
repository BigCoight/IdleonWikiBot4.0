"""The shared rare and mega-rare drop tables."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.plain_values import TextRows
from idleonwikibot.models.enemies.drop import Drop
from idleonwikibot.models.enemies.drop_table import DropTable
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import drop_inserts
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: Columns of a drop row. Chance comes before quantity, which is the opposite of
#: the order they read in and the easiest thing here to get wrong.
ITEM = section_column(0)
CHANCE = section_column(1)
QUANTITY = section_column(2)
QUEST = section_column(3)


def drop_from_row(row: list[Any]) -> Drop:
    """Build one drop from a four-column table row.

    Shared by the two drop-table repositories rather than living in a third
    module: they read the same row shape out of two different sections, and a
    second copy of the column order is a second place for it to go stale.

    Raises:
        ValueError: If the row is not four columns. Both sections are four
            columns in every one of their 2,087 rows, so a different width is
            the game having changed its layout.
    """
    if len(row) != QUEST + 1:
        raise ValueError(f"expected {QUEST + 1} columns, got {len(row)}: {row!r}")
    return Drop.of(
        item=row[ITEM],
        chance=row[CHANCE],
        quantity=row[QUANTITY],
        quest_link=row[QUEST],
    )


class DropTableRepo(Repository[DropTable]):
    """``DropTables``, plus the obols the engine splices in after load.

    The obols are in no section: the game adds them to
    ``CustomMaps.DropTables`` at run time, one place before the end of each
    table, which is where the table's own sub-table row sits. They are carried
    in `overrides/tables/drop_inserts.toml` with the engine's own code cited, and
    without them the exported tables disagree with the game by 18 rows.
    """

    tables_of = Section(TextRows, "DropTables", keyed=True)
    place = Place("Enemies", plumbing=True)

    def build(self) -> None:
        tables: dict[str, DropTable] = {}
        for name, rows in self.tables_of.items():
            drops = []
            for index, row in enumerate(rows.values):
                try:
                    drops.append(drop_from_row(row))
                except ValueError as error:
                    self.version.problem(f"DropTables[{name}][{index}]: {error}")
            table = DropTable(name=name, drops=drops)
            tables[name] = table
            self.add(name, table)
        self._insert_obols(tables)

    def _insert_obols(self, tables: dict[str, DropTable]) -> None:
        """Splice the engine's obol rows in where it puts them.

        Second from the end, matching the engine's ``splice(length - 1, 0, ...)``
        -- the last row of every one of these tables is its link to a mega-rare
        table, and the obol goes before it.
        """
        for insert in drop_inserts():
            if not insert.table:
                continue
            table = tables.get(insert.table)
            if table is None:
                self.version.problem(
                    f"overrides/tables/drop_inserts.toml adds {insert.item!r} to "
                    f"{insert.table!r}, which DropTables does not have"
                )
                continue
            table.drops.insert(
                max(len(table.drops) - 1, 0),
                Drop.of(
                    item=insert.item,
                    chance=insert.chance,
                    quantity=insert.quantity,
                ),
            )
