"""Publishes migration batch 5: Module:GameTable (templateCells reads an HTML
row), CardTable, CoralReef, WeeklyBattles, LimitedSpecials, and ItemUsedIn
with --itemusedin once its comparison is clean.

    publish_batch5.py [--itemusedin] [--go]
"""

import subprocess
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).parent
PAGES = [  # (title, revid built from, local file, base: a git ref or a file of the live text)
    ("Module:GameTable", 100098, "wiki/Module_GameTable.lua", "bd44dd26"),
    ("Module:CardTable", 98424, "wiki/Module_CardTable.lua", "bd44dd26"),
    ("Module:CoralReef", 99354, "wiki/Module_CoralReef.lua", "5400a729"),
    ("Module:WeeklyBattles", 99425, "wiki/Module_WeeklyBattles.lua", "5400a729"),
    ("Module:LimitedSpecials", 99447, "wiki/Module_LimitedSpecials.lua", HERE / "live_LimitedSpecials.lua"),
]
if "--itemusedin" in sys.argv:
    PAGES = [("Module:ItemUsedIn", 100126, "wiki/Module_ItemUsedIn.lua", HERE / "live_ItemUsedIn.lua")]
SUMMARIES = {"Module:GameTable": "W19: templateCells reads a row template that writes an HTML row"}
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
           SUMMARIES.get(title, "W19: tables drawn through Module:GameTable (migration batch 5)"))
    (ROOT / path).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
pages = set()
for title, _, _, _ in [x for x in PAGES if x[0] != "Module:GameTable"]:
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
