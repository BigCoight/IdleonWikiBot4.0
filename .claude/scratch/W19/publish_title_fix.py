"""Publishes the title option: Module:GameTable and Module:Summoning from the
local files. Each page must still be at the revision batch 1 saved and equal
that text (58390970); the revid is re-read before each save, and the saved
text written back. Then Summoning is purged."""

import subprocess
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
PAGES = [
    ("Module:GameTable", 99818, "wiki/Module_GameTable.lua", "W19: p.draw takes title, the column that names a row"),
    ("Module:Summoning", 99822, "wiki/Module_Summoning.lua", "W19: the battles are named by their opponent"),
]
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


for title, expected, path, _ in PAGES:
    old = subprocess.run(["git", "-C", str(ROOT), "show", f"58390970:{path}"], capture_output=True, text=True,
                         encoding="utf-8").stdout
    now = rev(title)
    if now["revid"] != expected or w.read(title).strip() != old.strip():
        raise SystemExit(f"{title} differs from what batch 1 saved ({now}); nothing written")
for title, expected, path, summary in PAGES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, (ROOT / path).read_text(encoding="utf-8"), summary)
    (ROOT / path).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
w._call({"action": "purge", "titles": "Summoning"}, post=True)
print("purged Summoning")
