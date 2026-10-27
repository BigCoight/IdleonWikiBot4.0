"""A shared drop table, the kind several monsters roll on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.enemies.drop import Drop


class DropTable(Model):
    """One entry of ``DropTables``.

    These are the rare and mega-rare tables: a monster's own list holds a row
    naming one of these with a chance, and the table is rolled on separately.
    ``DropTableSourceRepo`` is the same relationship read from the other end.

    ``name`` is the table's own key, carried on the row because the wiki needs
    to know whether a table is rare or mega-rare and the only thing that says so
    is the ``Super`` in the name. Called ``name`` and not ``subTable``, which
    would name the relationship rather than the thing.
    """

    name: str
    drops: list[Drop]

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.drops)} drops"
