"""The ledger of pages the bot made, and what makes a page bot-only.

``wiki/_bot_pages.json`` lists every page the bot created: its title, the
revision that created it, that revision's edit summary and how the bot knows
the page is its own. :meth:`~idleonwikibot.core.wiki.client.Wiki.edit` records
a page when it creates one. Pages made before the ledger existed were entered
by ``wiki-sandbox --backfill``, from the scripts and tests that name them and
from their edit summaries.

**The bot's account is the maintainer's account**, so authorship alone cannot
say a page is the bot's. A page is **bot-only** when it is in the ledger, every
revision is by the bot account, and each revision is one the ledger or a bot
summary accounts for. The bot writes a summary on every edit; a browser edit
leaves it blank or writes the interface's own (``Created page with``), and
such a revision is the maintainer's.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

#: The repository's copy of the ledger.
DEFAULT_LEDGER = Path(__file__).resolve().parents[3] / "wiki" / "_bot_pages.json"

#: How the interface words a summary it wrote itself. A revision carrying one
#: of these, or none, was saved from the browser and is not the bot's.
INTERFACE_SUMMARIES = (
    "Created page with",
    "Blanked the page",
    "Replaced content with",
    "Marked this version",
    "Undo",
    "Reverted",
    "Redirected",
    "Moved page",
)


@dataclass(frozen=True)
class Entry:
    """One page the bot made."""

    title: str
    #: The revision that created it, ``0`` where it is not known.
    revid: int
    #: That revision's edit summary.
    summary: str
    #: How the bot knows the page is its own.
    how: str


class Ledger:
    """The pages the bot made, read from and saved to one file.

    Args:
        path: The file, or ``None`` for a ledger that is never saved.
        entries: The pages it holds, by title.
    """

    def __init__(self, path: Path | None, entries: dict[str, Entry] | None = None) -> None:
        self.path = path
        self.entries: dict[str, Entry] = entries if entries is not None else {}

    @classmethod
    def load(cls, path: Path = DEFAULT_LEDGER) -> Ledger:
        """The ledger in ``path``; empty where the file does not exist."""
        if not path.exists():
            return cls(path)
        rows: list[dict[str, Any]] = json.loads(path.read_text(encoding="utf-8"))
        return cls(path, {row["title"]: Entry(**row) for row in rows})

    def get(self, title: str) -> Entry | None:
        return self.entries.get(title.replace("_", " "))

    def record(self, entry: Entry) -> None:
        """Enter a page and save the file, where the ledger has one."""
        self.entries[entry.title] = entry
        self.save()

    def save(self) -> None:
        if self.path is None:
            return
        rows = [asdict(one) for _, one in sorted(self.entries.items())]
        self.path.write_text(
            json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )


def bot_summary(comment: str) -> bool:
    """Whether an edit summary is one the bot wrote.

    Not blank, and not the interface's own wording.
    """
    return bool(comment.strip()) and not comment.startswith(INTERFACE_SUMMARIES)


def unaccounted(
    revisions: list[dict[str, Any]], entry: Entry | None, account: str
) -> list[str]:
    """Each revision the ledger and the bot's summaries do not account for.

    Args:
        revisions: The page's history as ``prop=revisions`` answers it, with
            ``revid``, ``user`` and ``comment``.
        entry: The page's ledger entry; ``None`` where it has none.
        account: The bot's account.

    Returns:
        One reason per revision: made by another account, or by this one
        without a bot summary. Empty where every revision is the bot's.
    """
    reasons = []
    for revision in revisions:
        user = str(revision.get("user", "a hidden user"))
        revid = revision.get("revid")
        if user != account:
            reasons.append(f"revision {revid} is by {user}")
        elif entry is not None and revid == entry.revid:
            continue
        elif not bot_summary(str(revision.get("comment", ""))):
            reasons.append(f"revision {revid} has no bot summary")
    return reasons
