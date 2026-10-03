"""Publishes the fold fix: Module:GameTable and its stylesheet from the local
files. Each page must still be at the revision W19 last saved and equal that
text (32e78b96); the revid is re-read before each save, and the saved text
written back. Then the 64 bot-table articles are purged."""

import json
import subprocess
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
PAGES = [
    ("Module:GameTable", 99828, "wiki/Module_GameTable.lua", "W19: cards fold as their table did"),
    ("Template:GameTable/styles.css", 99819, "wiki/Template_GameTable_styles.css",
     "W19: the cards' folding block carries the list's border and phone grid"),
]
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


for title, expected, path, _ in PAGES:
    old = subprocess.run(["git", "-C", str(ROOT), "show", f"32e78b96:{path}"], capture_output=True, text=True,
                         encoding="utf-8").stdout
    now = rev(title)
    if now["revid"] != expected or w.read(title).strip() != old.strip():
        raise SystemExit(f"{title} differs from what W19 saved ({now}); nothing written")
for title, expected, path, summary in PAGES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, (ROOT / path).read_text(encoding="utf-8"), summary)
    (ROOT / path).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
pages = sorted({p for v in json.load(open(sys.argv[1])).values() for p in v})
for at in range(0, len(pages), 20):
    w._call({"action": "purge", "titles": "|".join(pages[at:at + 20])}, post=True)
print("purged", len(pages))
