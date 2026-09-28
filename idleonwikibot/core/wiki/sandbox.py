"""What is in the logged-in account's sandbox, and which of it may be deleted.

The survey behind ``wiki-sandbox``. It lists every page under
``User:<account>/sandbox`` with what a person choosing deletions needs to see:
its size, its last edit, the Cargo rows it stores, and why it may not go. It
reads only. Deleting is :meth:`Wiki.delete`, which checks each page again, live,
at the moment it deletes.

**A sandbox page can hold Cargo rows.** A page that calls a store template
stores rows in that template's table, and deleting the page removes them. The
wiki's API does not say which tables a page stores in, so every declared table
is asked for rows whose ``_pageName`` is in the sandbox.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.errors import WikiError
from idleonwikibot.core.wiki.sandbox_client import (
    IMPORTED,
    USER_NAMESPACE,
    sandbox_refusals,
)

#: How many titles one ``prop=`` query carries.
BATCH = 50

#: The list properties a page's record is merged from across continuations.
LISTS = ("contributors", "linkshere", "transcludedin")

#: The reason written to the deletion log when a run names none.
REASON = "Unused sandbox page, deleted by the maintainer's choice (IdleonWikiBot)"


@dataclass
class SandboxPage:
    """One page under the sandbox, as a person choosing deletions sees it."""

    title: str
    #: Bytes of wikitext.
    size: int
    #: Who saved the latest revision, and when.
    last_user: str
    last_edit: str
    #: Rows it stores, by Cargo table.
    cargo: dict[str, int] = field(default_factory=dict)
    #: Why the client refuses to delete it; empty where it may go.
    refusals: list[str] = field(default_factory=list)
    #: Whether any revision is credited to ``imported>`` + the account.
    imported: bool = False

    @property
    def root(self) -> bool:
        """The sandbox page itself, which is never deleted."""
        return "/sandbox/" not in self.title

    @property
    def status(self) -> str:
        if self.root:
            return "root, never deleted"
        if self.refusals:
            return "refused: " + "; ".join(self.refusals)
        return "may be deleted"


def survey(wiki: Wiki) -> list[SandboxPage]:
    """Every page under the logged-in account's sandbox, the root included.

    Raises:
        WikiError: If nobody has logged in or the wiki refuses.
    """
    prefix = wiki.sandbox()
    root = prefix.rstrip("/")
    titles = [root] + _subpages(wiki, prefix)
    records: dict[str, dict[str, Any]] = {}
    for start in range(0, len(titles), BATCH):
        records.update(_records(wiki, titles[start : start + BATCH]))
    for title, unnamed in records.items():
        if unnamed.get("anoncontributors"):
            unnamed["editors"] = wiki.revision_authors(title)
    rows = cargo_rows(wiki, root)
    pages = []
    for title in titles:
        record = records.get(title)
        if record is None or "missing" in record:
            continue
        revision = (record.get("revisions") or [{}])[0]
        editors = {str(one["name"]) for one in record.get("contributors", [])}
        editors |= set(record.get("editors", []))
        pages.append(
            SandboxPage(
                title=title,
                size=int(record.get("length", 0)),
                last_user=str(revision.get("user", "")),
                last_edit=str(revision.get("timestamp", "")),
                cargo=rows.get(title, {}),
                refusals=sandbox_refusals(record, wiki.account),
                imported=IMPORTED + wiki.account in editors,
            )
        )
    return pages


def cargo_rows(wiki: Wiki, root: str) -> dict[str, dict[str, int]]:
    """Rows stored by pages under ``root``, by page and then by table.

    Raises:
        WikiError: If ``root`` holds an apostrophe, which the ``where`` clause
            cannot carry safely.
    """
    if "'" in root:
        raise WikiError(f"{root}: an apostrophe cannot be matched in a Cargo where")
    tables = [str(one) for one in wiki._call({"action": "cargotables"})["cargotables"]]
    found: dict[str, dict[str, int]] = {}
    for table in tables:
        offset = 0
        while True:
            body = wiki._call(
                {
                    "action": "cargoquery",
                    "tables": table,
                    "fields": "_pageName=page",
                    "where": f"_pageName = '{root}' OR _pageName LIKE '{root}/%'",
                    "limit": "500",
                    "offset": str(offset),
                }
            )
            got = [str(one["title"]["page"]) for one in body["cargoquery"]]
            for page in got:
                found.setdefault(page, {})
                found[page][table] = found[page].get(table, 0) + 1
            if len(got) < 500:
                break
            offset += 500
    return found


def render(pages: list[SandboxPage], named: set[str]) -> str:
    """The plan: every page, the named ones marked, the refusals said.

    Args:
        pages: The survey.
        named: The titles the maintainer named for deletion.
    """
    lines = [
        f"{'':2} {'size':>7}  {'last edit':<20} {'by':<14} {'cargo':<22} title -- status"
    ]
    for page in pages:
        mark = "D " if page.title in named and not page.refusals and not page.root else "  "
        if page.title in named and (page.refusals or page.root):
            mark = "! "
        cargo = ", ".join(f"{table} {count}" for table, count in page.cargo.items())
        flag = " (imported revisions)" if page.imported else ""
        lines.append(
            f"{mark}{page.size:>7,}  {page.last_edit[:19]:<20} {page.last_user[:14]:<14} "
            f"{cargo[:22]:<22} {page.title} -- {page.status}{flag}"
        )
    return "\n".join(lines)


def _subpages(wiki: Wiki, prefix: str) -> list[str]:
    """Every title under ``prefix``, in the wiki's order."""
    found: list[str] = []
    cont: dict[str, str] = {}
    while True:
        body = wiki._call(
            {
                "action": "query",
                "list": "allpages",
                "apnamespace": str(USER_NAMESPACE),
                "apprefix": prefix.removeprefix("User:"),
                "aplimit": "500",
                **cont,
            }
        )
        found += [str(one["title"]) for one in body["query"]["allpages"]]
        if "continue" not in body:
            return found
        cont = body["continue"]


def _records(wiki: Wiki, titles: list[str]) -> dict[str, dict[str, Any]]:
    """Each page's record, its lists merged across the wiki's continuations."""
    merged: dict[str, dict[str, Any]] = {}
    cont: dict[str, str] = {}
    while True:
        body = wiki._call(
            {
                "action": "query",
                "titles": "|".join(titles),
                "prop": "info|revisions|contributors|linkshere|transcludedin",
                "rvprop": "user|timestamp",
                "pclimit": "max",
                "lhlimit": "max",
                "tilimit": "max",
                **cont,
            }
        )
        for page in body["query"]["pages"].values():
            record = merged.setdefault(str(page["title"]), {})
            for key, value in page.items():
                if key in LISTS:
                    record.setdefault(key, []).extend(value)
                elif key == "anoncontributors":
                    record[key] = record.get(key, 0) + value
                else:
                    record.setdefault(key, value)
        if "continue" not in body:
            return merged
        cont = body["continue"]
