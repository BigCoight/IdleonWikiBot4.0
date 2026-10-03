"""Publishes the card fix: Module:GameTable and its stylesheet from the local
files. Each page must still be at the revision W19 saved and equal the copy
the fix was built on (e239809b^); the revid is re-read before each save, and
the saved text written back. Then the 64 articles are purged."""

import json
import subprocess
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
PAGES = [
    ("Module:GameTable", 99692, "wiki/Module_GameTable.lua",
     "W19: cards read the editors' notes; a table with no name column has no name; further text columns as lines"),
    ("Template:GameTable/styles.css", 99693, "wiki/Template_GameTable_styles.css",
     "W19: pictures up to 80 px, chips wrap, no-name lists, labelled text lines"),
]
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


for title, expected, path, _ in PAGES:
    base = rev(title)
    old = subprocess.run(["git", "-C", str(ROOT), "show", f"e239809b^:{path}"], capture_output=True, text=True,
                         encoding="utf-8").stdout
    if base["revid"] != expected or w.read(title).strip() != old.strip():
        raise SystemExit(f"{title} differs from what W19 saved ({base}); nothing written")
for title, expected, path, summary in PAGES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, (ROOT / path).read_text(encoding="utf-8"), summary)
    (ROOT / path).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
emb = json.load(open(sys.argv[1]))
pages = sorted({p for v in emb.values() for p in v})
for i in range(0, len(pages), 20):
    w._call({"action": "purge", "titles": "|".join(pages[i:i + 20])}, post=True)
print("purged", len(pages))
