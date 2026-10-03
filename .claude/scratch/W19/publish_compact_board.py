"""Publishes the compact board option: Module:GameTable, its stylesheet and
Module:Research from the local files. Each page must still be at the
revision W19 saved and equal the committed copy; the revid is re-read before
each save, and the saved text written back."""

import subprocess
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
PAGES = [
    ("Module:GameTable", 99684, "wiki/Module_GameTable.lua", "W19: p.cards takes compact (tiles and a key at every width)"),
    ("Template:GameTable/styles.css", 99685, "wiki/Template_GameTable_styles.css",
     "W19: tile labels on one line, no paragraph gap in the key, compact boards"),
    ("Module:Research", 99686, "wiki/Module_Research.lua", "W19: the Research Grid is a compact board"),
]
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


for title, expected, path, _ in PAGES:
    base = rev(title)
    old = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{path}"], capture_output=True, text=True,
                         encoding="utf-8").stdout
    if base["revid"] != expected or w.read(title).strip() != old.strip():
        raise SystemExit(f"{title} differs from what W19 saved ({base}); nothing written")
for title, expected, path, summary in PAGES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, (ROOT / path).read_text(encoding="utf-8"), summary)
    (ROOT / path).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
for title in ("Research", "Gaming", "Killroy's Slaughterhouse", "Forging", "Smithing"):
    w._call({"action": "purge", "titles": title}, post=True)
print("purged")
