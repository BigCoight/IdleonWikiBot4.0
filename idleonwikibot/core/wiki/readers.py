"""The articles that show a data page's rows: found by walking what loads it, once per run."""

from __future__ import annotations

import re
from collections.abc import Collection

from idleonwikibot.core.wiki.client import Wiki

#: The namespaces a reader can pass through on its way to an article. Everything
#: else (Help, User, Talk) is a page about the data, not a use of it.
CARRIERS = ("Module", "Template", "Data")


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

    def embedded_in(self, title: str) -> list[str]:
        if title not in self._embedded:
            self._embedded[title] = self.wiki.embedded_in(title)
        return self._embedded[title]

    def carriers(self, table: str) -> list[str]:
        """The templates and modules that query a Cargo table."""
        if table not in self._carriers:
            self._carriers[table] = [
                title for title in self.wiki.search_text(table, "10|828")
                if (text := self.wiki.read(title)) and _queries(text, table)
            ]
        return self._carriers[table]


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
