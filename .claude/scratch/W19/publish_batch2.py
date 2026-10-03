"""Publishes migration batch 2: Module:GameTable (the attrs option), Forging,
Spelunking, Arcade and SailingShips. Each page must still be at the revision
it was built from and equal that text; the revid is re-read before each save,
and the saved text written back. Then every article using one of them is
purged.

    publish_batch2.py [--go]
"""

import subprocess
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
PAGES = [  # (title, revid built from, local file, base: a git ref or a file of the live text)
    ("Module:GameTable", 99834, "wiki/Module_GameTable.lua", "46ddc051"),
    ("Module:Forging", 99173, "wiki/Module_Forging.lua", "46ddc051"),
    ("Module:Spelunking", 99690, "wiki/Module_Spelunking.lua", "46ddc051"),
    ("Module:Arcade", 99792, "wiki/Module_Arcade.lua", HERE / "live_Arcade.lua"),
    ("Module:SailingShips", 99786, "wiki/Module_SailingShips.lua", HERE / "live_SailingShips.lua"),
]
SUMMARIES = {"Module:GameTable": "W19: p.draw takes attrs for the table's tag"}
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def base_text(path, base):
    if isinstance(base, Path):
        return base.read_text(encoding="utf-8")
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{base}:{path}"], capture_output=True, text=True,
                          encoding="utf-8").stdout


for title, expected, path, base in PAGES:
    now = rev(title)
    if now["revid"] != expected or w.read(title).strip() != base_text(path, base).strip():
        raise SystemExit(f"{title} differs from what it was built on ({now}); nothing written")
    print(f"{title}: at {expected}, as built on")
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing saved")
for title, expected, path, _ in PAGES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, (ROOT / path).read_text(encoding="utf-8"),
           SUMMARIES.get(title, "W19: tables drawn through Module:GameTable (migration batch 2)"))
    (ROOT / path).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
pages = set()
for title, _, _, _ in PAGES[1:]:
    cont = {}
    while True:
        got = w._call({"action": "query", "list": "embeddedin", "eititle": title, "eilimit": "500",
                       "einamespace": "0", **cont})
        pages |= {p["title"] for p in got["query"]["embeddedin"]}
        if "continue" not in got:
            break
        cont = got["continue"]
pages = sorted(pages)
for at in range(0, len(pages), 20):
    w._call({"action": "purge", "titles": "|".join(pages[at:at + 20])}, post=True)
print("purged", len(pages), pages)
