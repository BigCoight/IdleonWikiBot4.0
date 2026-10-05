"""What sandbox pages there are, and which of them may be deleted.

The survey behind ``wiki-sandbox``. It lists every sandbox the bot may ever
delete -- the subpages of ``User:<account>/sandbox/`` and the ``Module:`` and
``Template:`` pages named ``*/sandbox`` or ``*/test`` -- with what a person
choosing deletions needs to see: its size, its last edit, the Cargo rows it
stores, its place in the ledger and why it may not go. It reads only. Deleting
is :meth:`Wiki.delete`, which checks each page again, live, at the moment it
deletes.

**A sandbox page can hold Cargo rows.** A page that calls a store template
stores rows in that template's table, and deleting the page removes them. The
wiki's API does not say which tables a page stores in, so every declared table
is asked for rows whose ``_pageName`` is in the user sandbox.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.errors import WikiError
from idleonwikibot.core.wiki.ledger import Entry, Ledger, unaccounted
from idleonwikibot.core.wiki.sandbox_client import (
    MODULE_NAMESPACE,
    SANDBOX_SUFFIXES,
    TEMPLATE_NAMESPACE,
    USER_NAMESPACE,
    is_sandbox,
    sandbox_refusals,
)

#: How many titles one ``prop=`` query carries.
BATCH = 50

#: The list properties a page's record is merged from across continuations.
LISTS = ("linkshere", "transcludedin")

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
    #: How the ledger knows the page, empty where it is not in it.
    ledger: str = ""
    #: Every revision, with its id, author and summary.
    revisions: list[dict[str, Any]] = field(default_factory=list, repr=False)

    #: The sandbox's own page or one of the maintainer's, never deleted.
    root: bool = False

    @property
    def status(self) -> str:
        if self.root:
            return "kept, never deleted"
        if self.refusals:
            return "refused: " + "; ".join(self.refusals)
        return "may be deleted"


def survey(wiki: Wiki, ledger: Ledger | None = None) -> list[SandboxPage]:
    """Every sandbox the bot may delete, and the pages kept beside them.

    The user sandbox's root and every page of the maintainer's under the
    account are listed as kept; every other title is a sandbox of the three
    kinds :func:`~idleonwikibot.core.wiki.sandbox_client.is_sandbox` accepts.

    Args:
        wiki: A logged-in session.
        ledger: The pages the bot made; the wiki's own ledger where omitted.

    Raises:
        WikiError: If nobody has logged in or the wiki refuses.
    """
    ledger = ledger if ledger is not None else wiki.ledger_of_pages()
    account = wiki.account
    prefix = wiki.sandbox()
    root = prefix.rstrip("/")
    titles = sorted({root, *_user_pages(wiki, account), *_module_template_sandboxes(wiki)})
    records: dict[str, dict[str, Any]] = {}
    for start in range(0, len(titles), BATCH):
        records.update(_records(wiki, titles[start : start + BATCH]))
    rows = cargo_rows(wiki, root)
    pages = []
    for title in titles:
        record = records.get(title)
        if record is None or "missing" in record:
            continue
        revision = (record.get("revisions") or [{}])[0]
        history = wiki.revision_history(title)
        kept = not is_sandbox(title, record.get("ns"), account)
        entry = ledger.get(title)
        record["revisions"] = history
        pages.append(
            SandboxPage(
                title=title,
                size=int(record.get("length", 0)),
                last_user=str(revision.get("user", "")),
                last_edit=str(revision.get("timestamp", "")),
                cargo=rows.get(title, {}),
                refusals=[] if kept else sandbox_refusals(record, account, entry),
                ledger=entry.how if entry else "",
                revisions=history,
                root=kept,
            )
        )
    return pages


def backfill(
    pages: list[SandboxPage], ledger: Ledger, account: str, evidence: dict[str, str]
) -> list[Entry]:
    """The pages the bot made that the ledger does not hold yet.

    **A page enters when it could be bot-only**: not one of the maintainer's,
    and every revision by the bot account with a summary the bot wrote. A page
    with a blank or interface summary, or another author, is the maintainer's
    or another editor's and is left out. How the page was matched is kept.

    Args:
        pages: The survey.
        ledger: The ledger as it stands.
        account: The bot's account.
        evidence: A file that names the page, by title, where one does.

    Returns:
        One entry for each page to add, with its creating revision.
    """
    found = []
    for page in pages:
        if page.root or ledger.get(page.title) or not page.revisions:
            continue
        if unaccounted(page.revisions, None, account):
            continue
        first = min(page.revisions, key=lambda one: str(one["timestamp"]))
        how = f"named in {evidence[page.title]}" if page.title in evidence else "edit summaries"
        found.append(Entry(page.title, int(first["revid"]), str(first.get("comment", "")), how))
    return found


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
        flag = f" [{page.ledger}]" if page.ledger else ""
        lines.append(
            f"{mark}{page.size:>7,}  {page.last_edit[:19]:<20} {page.last_user[:14]:<14} "
            f"{cargo[:22]:<22} {page.title} -- {page.status}{flag}"
        )
    return "\n".join(lines)


#: The places that may name a page the bot made, and the files read there.
EVIDENCE_PLACES = (".claude", "idleonwikibot", "tests", "wiki/_pages.json")
EVIDENCE_SUFFIXES = (".py", ".md", ".toml", ".json")


def repo_evidence(titles: list[str], root: Path) -> dict[str, str]:
    """The first file in the repository that names each page, where one does.

    A page is named by its title, or, for a subpage of the user sandbox, by the
    part after ``sandbox/`` where that is longer than a word's worth.

    Args:
        titles: The pages to look for.
        root: The repository's root.
    """
    texts: dict[str, str] = {}
    for place in EVIDENCE_PLACES:
        for path in sorted(root.joinpath(place).rglob("*") if root.joinpath(place).is_dir()
                           else [root / place]):
            if path.suffix in EVIDENCE_SUFFIXES and path.is_file() and path.stat().st_size < 3_000_000:
                texts[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8", errors="ignore")
    found = {}
    for title in titles:
        keys = [title, title.replace(" ", "_")]
        if "/sandbox/" in title:
            tail = title.split("/sandbox/", 1)[1]
            if len(tail) > 5:
                keys.append(tail)
        for name, text in texts.items():
            if any(key in text for key in keys):
                found[title] = name
                break
    return found


def _all_pages(wiki: Wiki, namespace: int, prefix: str = "") -> list[str]:
    """Every title in a namespace that starts with ``prefix``, in the wiki's order."""
    found: list[str] = []
    cont: dict[str, str] = {}
    while True:
        body = wiki._call(
            {
                "action": "query",
                "list": "allpages",
                "apnamespace": str(namespace),
                "apprefix": prefix,
                "aplimit": "500",
                **cont,
            }
        )
        found += [str(one["title"]) for one in body["query"]["allpages"]]
        if "continue" not in body:
            return found
        cont = body["continue"]


def _user_pages(wiki: Wiki, account: str) -> list[str]:
    """Every page under the account: its sandbox and the maintainer's own."""
    return _all_pages(wiki, USER_NAMESPACE, account)


def _module_template_sandboxes(wiki: Wiki) -> list[str]:
    """Every ``Module:`` and ``Template:`` page named ``*/sandbox`` or ``*/test``."""
    return [
        title
        for namespace in (MODULE_NAMESPACE, TEMPLATE_NAMESPACE)
        for title in _all_pages(wiki, namespace)
        if title.endswith(SANDBOX_SUFFIXES)
    ]


def _records(wiki: Wiki, titles: list[str]) -> dict[str, dict[str, Any]]:
    """Each page's record, its lists merged across the wiki's continuations."""
    merged: dict[str, dict[str, Any]] = {}
    cont: dict[str, str] = {}
    while True:
        body = wiki._call(
            {
                "action": "query",
                "titles": "|".join(titles),
                "prop": "info|revisions|linkshere|transcludedin",
                "rvprop": "user|timestamp",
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
                else:
                    record.setdefault(key, value)
        if "continue" not in body:
            return merged
        cont = body["continue"]
