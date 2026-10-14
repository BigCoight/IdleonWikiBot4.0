"""Write local files as pages under the account's own sandbox.

``wiki-sandbox --write`` lists what a write would do and sends nothing; with
``--upload`` it saves each page, checks the save by reading the revision back,
and leaves the ledger (:mod:`idleonwikibot.core.wiki.ledger`) to
:meth:`Wiki.edit`, which enters every page the save creates -- so ``--delete``
can remove it afterwards.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.core.wiki.client import Refused, Wiki, WikiError

#: The wiki's refusal that a second attempt usually clears.
RETRY_ON = "DBQueryError"
SUMMARY = "Sandbox draft: {}"


@dataclass(frozen=True)
class Write:
    """One page to write."""

    title: str
    text: str
    #: ``"new"``, or ``"replaces the page by <user>"``.
    state: str


def split_pairs(items: list[str]) -> dict[str, Path]:
    """``"<title>=<file>"`` pairs as a title -> file map.

    Raises:
        Refused: If an item has no ``=``, or a title or file is empty.
    """
    out: dict[str, Path] = {}
    for item in items:
        title, found, name = item.rpartition("=")
        if not found or not title.strip() or not name.strip():
            raise Refused(f"{item!r}: expected \"<sub title>=<file>\"")
        out[title.strip()] = Path(name.strip())
    return out


def full_title(prefix: str, given: str) -> str:
    """A title as a page of the sandbox ``prefix``, or a refusal.

    ``given`` is the part after ``User:<account>/sandbox/``, or a full title that
    already begins with that prefix.
    """
    given = given.strip().replace("_", " ")
    title = given if given.startswith(prefix) else prefix + given
    rest = title[len(prefix):]
    if not rest or rest.startswith("/") or ".." in rest.split("/"):
        raise Refused(f"{given}: not a page under {prefix}")
    return title


def plan(wiki: Wiki, files: dict[str, Path]) -> list[Write]:
    """Each page's text and whether it is new, read from the live wiki.

    Raises:
        Refused: For a title outside the account's sandbox, or a missing file.
    """
    prefix = wiki.sandbox()
    texts: dict[str, str] = {}
    for given, path in files.items():
        if not path.is_file():
            raise Refused(f"{path}: no such file")
        texts[full_title(prefix, given)] = path.read_text(encoding="utf-8")
    live = wiki.revisions(list(texts))
    out = []
    for title, text in texts.items():
        found = live.get(title)
        out.append(Write(title, text, "new" if found is None else f"replaces the page by {found.user}"))
    return out


def save(wiki: Wiki, one: Write) -> bool:
    """Save one page, retry once on a database error, and read the revision back.

    Returns:
        Whether the page is on the wiki afterwards.
    """
    summary = SUMMARY.format(one.title.removeprefix(wiki.sandbox()))
    try:
        wiki.edit(one.title, one.text, summary)
    except WikiError as error:
        if RETRY_ON not in str(error):
            raise
        wiki.edit(one.title, one.text, summary)
    return wiki.revisions([one.title]).get(one.title) is not None
