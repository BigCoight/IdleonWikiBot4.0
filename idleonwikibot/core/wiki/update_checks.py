"""Before and after a data page is sent: who reads it, and whether those pages still render.

**A page is checked before it is sent.** Each reader is rendered with the new
data in place of the live page (TemplateSandbox), and a problem it would show
that it does not show now stops the run before anything is written: a subject
module reading a field the new data no longer publishes says so in red.

**Readers are followed, not listed.** A data page is loaded by a module; a
template calls the module; an article calls the template. Another path goes
through Cargo: a template that queries a table the data page fills reads the
page as well, though nothing transcludes it. Both are followed, so a subject
that gains a reader is purged without anyone remembering to say so.
"""

from __future__ import annotations

import re
import time
from collections.abc import Callable, Collection, Iterable
from concurrent.futures import ThreadPoolExecutor

from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.data_page import DataPage

#: The namespaces a reader can pass through on its way to an article. Everything
#: else (Help, User, Talk) is a page about the data, not a use of it.
CARRIERS = ("Module", "Template", "Data")

#: What a render must not hold. A Lua error and an `#ifexpr` error both
#: print `class="error"`; the number templates print the other two.
SIGNS = {
    'class="error"': "error",
    "scribunto-error": "Lua error",
    "BAD NUMBER": "<BAD NUMBER>",
    "1 in INF": "1 in INF",
}

#: How many pages of each kind an ordinary run parses. A full scan of every item
#: page is thousands of parses; `--scan-all` asks for it.
SAMPLE = 50

#: How many pages are parsed at once. Every parse only reads, so they overlap; the wiki
#: answers a handful of readers at a time without throttling.
WORKERS = 6

#: How often a parse the wiki's edge refused (a 5xx) is tried, and the seconds waited before the next.
ATTEMPTS, PAUSE = 4, 5.0


def _retried[T](call: Callable[[], T]) -> T:
    """``call()``, tried again where the wiki's edge answered with a server error.

    Raises:
        WikiError: If the last attempt fails, or the wiki refused for any other reason.
    """
    for attempt in range(1, ATTEMPTS + 1):
        try:
            return call()
        except WikiError as error:
            if attempt == ATTEMPTS or "HTTP Error 5" not in str(error):
                raise
            time.sleep(PAUSE * attempt)
    raise AssertionError("unreachable")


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


def readers_of(wiki: Wiki, data_title: str, tables: Collection[str]) -> list[str]:
    """The articles that show a data page's rows, sorted.

    Args:
        wiki: A client; reading only.
        data_title: The ``Module:X/data.json`` page.
        tables: The Cargo tables it fills; a carrier that queries one is
            followed as if it had loaded the data.
    """
    queue = [data_title]
    for table in sorted(tables):
        for title in wiki.search_text(table, "10|828"):
            text = wiki.read(title)
            if text and _queries(text, table):
                queue.append(title)
    seen = set(queue)
    articles: set[str] = set()
    while queue:
        for title in wiki.embedded_in(queue.pop()):
            if title in seen:
                continue
            seen.add(title)
            space = _namespace(title)
            if space in CARRIERS:
                queue.append(title)
            elif space == "":
                articles.add(title)
    return sorted(articles)


def problems(html: str) -> list[str]:
    """What is wrong with a render, by name; empty when nothing is."""
    return [name for sign, name in SIGNS.items() if sign in html or sign.replace("<", "&lt;") in html]


def chosen(articles: Iterable[str], system: Collection[str], everything: bool) -> list[str]:
    """Which readers to parse: the system articles, and a sample of the rest.

    Args:
        articles: Every reader.
        system: Readers that carry the full notice, which are few and each its
            own page, so all of them are parsed.
        everything: Parse every reader.
    """
    pages = sorted(articles)
    if everything:
        return pages
    system_set = set(system)
    rest = [one for one in pages if one not in system_set]
    step = max(1, len(rest) // SAMPLE)
    return [one for one in pages if one in system_set] + rest[::step][:SAMPLE]


def would_break(
    wiki: Wiki, page: DataPage, titles: Iterable[str], note: Callable[[str], None] = lambda _: None
) -> dict[str, list[str]]:
    """The problems each page would show with ``page``'s new text that it does not show now, by title.

    A page is rendered once with the new data. Only where that render has a problem is it rendered
    again as it stands, to tell the new data's problems from the ones the page already shows.
    """

    def check(title: str) -> list[str]:
        note(title)
        text = wiki.read(title)
        if text is None:
            return []
        then = problems(_retried(lambda: wiki.rendered_with(title, text, page.title, page.text, page.content_model)))
        if not then:
            return []
        now = problems(_retried(lambda: wiki.rendered(title)))
        return [one for one in then if one not in now]

    ordered = list(titles)
    with ThreadPoolExecutor(WORKERS) as pool:
        results = list(pool.map(check, ordered))
    return {title: new for title, new in zip(ordered, results, strict=True) if new}


def scan(
    wiki: Wiki, titles: Iterable[str], note: Callable[[str], None] = lambda _: None
) -> dict[str, list[str]]:
    """Parse each page and return the problems found, by title."""

    def check(title: str) -> list[str]:
        note(title)
        return problems(_retried(lambda: wiki.rendered(title)))

    ordered = list(titles)
    with ThreadPoolExecutor(WORKERS) as pool:
        results = list(pool.map(check, ordered))
    return {title: bad for title, bad in zip(ordered, results, strict=True) if bad}
