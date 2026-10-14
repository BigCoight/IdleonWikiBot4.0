"""Sandbox and article pages for the Pet Mart and Tournament drafts.

    python .claude/scratch/W58/sandbox.py [--articles] [--go]

Dry by default: prints each title, its size, and whether it is new. A page that already exists is never replaced.
"""

from __future__ import annotations

import argparse
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

DRAFTS = ROOT / ".claude" / "context" / "drafts-W58"
TITLES = {
    "Pet Mart": "Pet_Mart", "Pet Mart/History": "Pet_Mart_History",
    "Tournament": "Tournament", "Tournament/Raids": "Tournament_Raids",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", action="store_true")
    parser.add_argument("--articles", action="store_true")
    args = parser.parse_args()
    prefix = "" if args.articles else "User:BigCoight/sandbox/"
    pages = {prefix + t: (DRAFTS / f"{f}.wiki").read_text(encoding="utf-8") for t, f in TITLES.items()}
    if args.articles:
        pages["Tournament Shop"] = "#REDIRECT [[Pet Mart]]"
    wiki = Wiki(DEFAULT_API)
    live = wiki.revisions(list(pages))
    for title, text in pages.items():
        print(f"{title}: {len(text):,} bytes, {'new' if live.get(title) is None else 'EXISTS'}")
    if any(live.get(t) is not None for t in pages):
        print("a title exists; nothing is written")
        return 1
    if not args.go:
        return 0
    wiki.log_in(*upload.credentials(None, None))
    summaries = {t: ("Redirect to Pet Mart" if t == "Tournament Shop" else
                     ("Create " if args.articles else "Sandbox draft: ") + t.removeprefix(prefix))
                 for t in pages}
    for title, text in pages.items():
        summary = summaries[title]
        wiki.edit(title, text, summary)
        try:
            got = wiki.revisions([title])[title]
        except WikiError:
            got = wiki.revisions([title])[title]
        print(f"saved {title}: {'ok' if got is not None else 'NOT FOUND'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
