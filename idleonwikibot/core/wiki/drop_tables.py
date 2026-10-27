"""The shared drop tables, one page each.

A rare table is not a thing in the game world -- it is a list several monsters
point at -- so its page says what drops from it and lets the wiki work out which
monsters those are.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.drops import table_page
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo


def pages(source: Source) -> list[tuple[str, str]]:
    """Every shared drop table's page, by the table's own name."""
    return [
        (str(table.name), table_page(str(table.name), list(table.drops), source))
        for _key, table in source.repo(DropTableRepo).items()
    ]
