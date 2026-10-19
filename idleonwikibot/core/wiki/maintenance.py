"""Pages that transclude a template, and what to do to them: purge or null-edit.

A **purge** re-renders a page from its current text; it is enough where a
template changed what it draws and nothing is stored. A **null edit** saves the
page's own text -- no revision, and the page is parsed again, which is what
stores Cargo rows and records a page's search image (:meth:`Wiki.null_edit`).
"""

from __future__ import annotations

import time
from collections.abc import Callable, Sequence

from idleonwikibot.core.wiki.client import Wiki, WikiError

#: Seconds between batches, so a long run does not load the wiki.
PAUSE = 0.2
#: Pages per progress line.
PROGRESS = 100


def unstored(wiki: Wiki, template: str, table: str, namespace: str | None) -> tuple[list[str], int]:
    """Pages that call ``template`` and hold no row in the Cargo ``table``.

    Returns:
        ``(the pages without rows, how many call the template)``.
    """
    calling = wiki.embedded_in(template, namespace=namespace)
    have: set[str] = set()
    at = 0
    while True:
        got = wiki._call({"action": "cargoquery", "tables": table, "fields": "_pageName=Page",
                          "limit": "500", "offset": str(at)})
        rows = [one["title"]["Page"] for one in got.get("cargoquery", [])]
        have |= set(rows)
        at += len(rows)
        if len(rows) < 500:
            break
    return sorted(one for one in calling if one not in have), len(calling)


def purge(wiki: Wiki, titles: Sequence[str], say: Callable[[str], None] = print) -> tuple[int, int]:
    """Purge the pages; returns ``(purged, failed)``."""
    failed = 0
    for at in range(0, len(titles), 20):
        batch = titles[at : at + 20]
        try:
            wiki.purge(batch)
        except WikiError as error:
            failed += len(batch)
            say(f"  failed at {batch[0]}: {error}")
        if (at // 20) % 10 == 0:
            say(f"  {min(at + 20, len(titles))}/{len(titles)}")
        time.sleep(PAUSE)
    return len(titles) - failed, failed


def null_edit(wiki: Wiki, titles: Sequence[str], say: Callable[[str], None] = print) -> tuple[int, list[tuple[str, str]]]:
    """Null-edit the pages; returns ``(done, [(title, error)])``."""
    done, failed = 0, []
    for at, title in enumerate(titles, start=1):
        try:
            done += wiki.null_edit(title, "")
        except WikiError as error:
            failed.append((title, str(error)))
        if at % PROGRESS == 0:
            say(f"  {at}/{len(titles)}")
        time.sleep(PAUSE)
    return done, failed
