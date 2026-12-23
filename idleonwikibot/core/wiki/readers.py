"""The articles that show a data page's rows: found by walking what loads it, once per run."""

from __future__ import annotations

import re
from collections.abc import Collection

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.update_checks import item_names_of, read_in_batches

#: The namespaces a reader can pass through on its way to an article. Everything
#: else (Help, User, Talk) is a page about the data, not a use of it.
CARRIERS = ("Module", "Template", "Data")

#: What a page that is not code ends with: it names a table where its rows or styles do, and queries none.
NOT_CODE = (".json", ".css")


def _queries(text: str, table: str) -> bool:
    """Whether a module or template's text queries this Cargo table."""
    return bool(
        re.search(
            rf"(?:tables?\s*=|cargo\.query\()\s*['\"]?[^\n|}}]{{0,120}}?\b{re.escape(table)}\b",
            text,
        )
    )


def _namespace(title: str) -> str:
    return title.split(":", 1)[0] if ":" in title else ""


class Lookups:
    """The wiki's answers a run asks more than once, asked once.

    Data pages share their readers' carriers (every item page's templates and
    modules), so a run sending several walks the same pages; each page's
    transclusions and each Cargo table's querying carriers are kept for the run.
    """

    def __init__(self, wiki: Wiki) -> None:
        self.wiki = wiki
        self._embedded: dict[str, list[str]] = {}
        self._carriers: dict[str, list[str]] = {}
        self._item_names: dict[str, str] | None = None

    def embedded_in(self, title: str) -> list[str]:
        if title not in self._embedded:
            self._embedded[title] = self.wiki.embedded_in(title)
        return self._embedded[title]

    def carriers(self, table: str) -> list[str]:
        """The templates and modules that query a Cargo table."""
        if table not in self._carriers:
            named = [one for one in self.wiki.search_text(table, "10|828") if not one.endswith(NOT_CODE)]
            texts = read_in_batches(self.wiki, named)
            self._carriers[table] = [one for one in named if (text := texts.get(one)) and _queries(text, table)]
        return self._carriers[table]

    def item_names(self) -> dict[str, str]:
        """Item ids to the names of their pages, from the Item data page as it stands."""
        if self._item_names is None:
            self._item_names = item_names_of(self.wiki.read("Module:Item/data.json") or "{}")
        return self._item_names


def readers_of(wiki: Wiki, data_title: str, tables: Collection[str], lookups: Lookups | None = None) -> list[str]:
    """The articles that show a data page's rows, sorted.

    Args:
        wiki: A client; reading only.
        data_title: The ``Module:X/data.json`` page.
        tables: The Cargo tables it fills; a carrier that queries one is
            followed as if it had loaded the data.
        lookups: The run's shared answers; a run sending several pages passes one.
    """
    asked = lookups or Lookups(wiki)
    queue = [data_title]
    for table in sorted(tables):
        queue += asked.carriers(table)
    seen = set(queue)
    articles: set[str] = set()
    while queue:
        for title in asked.embedded_in(queue.pop()):
            if title in seen:
                continue
            seen.add(title)
            space = _namespace(title)
            if space in CARRIERS:
                queue.append(title)
            elif space == "":
                articles.add(title)
    return sorted(articles)
