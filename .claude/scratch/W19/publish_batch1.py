"""Publishes migration batch 1: Module:GameTable and its stylesheet, and eight
modules moved onto it. Each page must still be at the revision it was built
from and equal that revision's text; the revid is re-read before each save,
and the saved text written back. Then every article using one of them is
purged.

    publish_batch1.py <cooking base text file> [--go]
"""

import subprocess
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
COOKING_BASE = Path(sys.argv[1]).read_text(encoding="utf-8")
SUMMARY = "W19: tables drawn through Module:GameTable (migration batch 1)"
PAGES = [  # (title, revid built from, local file, base: a git ref or the text itself)
    ("Module:GameTable", 99696, "wiki/Module_GameTable.lua", "8b289669"),
    ("Template:GameTable/styles.css", 99697, "wiki/Template_GameTable_styles.css", "8b289669"),
    ("Module:Dungeons", 99759, "wiki/Module_Dungeons.lua",
     (ROOT / ".claude/scratch/W19/live_Dungeons.lua").read_text(encoding="utf-8")),
    ("Module:Cooking", 99723, "wiki/Module_Cooking.lua", COOKING_BASE),
    ("Module:Summoning", 98394, "wiki/Module_Summoning.lua", "aef5d51c^"),
    ("Module:Killroy", 99473, "wiki/Module_Killroy.lua", "aef5d51c^"),
    ("Module:Alchemy", 99687, "wiki/Module_Alchemy.lua", "aef5d51c^"),
    ("Module:SushiStation", 97935, "wiki/Module_SushiStation.lua", "aef5d51c^"),
    ("Module:RoyalArmory", 99181, "wiki/Module_RoyalArmory.lua", "aef5d51c^"),
    ("Module:SetTable", 97580, "wiki/Module_SetTable.lua", "aef5d51c^"),
]
SUMMARIES = {
    "Module:GameTable": "W19: card pictures in one box per table; an empty table keeps its headings; "
                        "T.templateCells; a card's text lines in one block (they overlapped on a desktop)",
    "Template:GameTable/styles.css": "W19: card pictures in one fixed box per table",
}
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def base_text(path, base):
    if "\n" in base:
        return base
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
    w.edit(title, (ROOT / path).read_text(encoding="utf-8"), SUMMARIES.get(title, SUMMARY))
    (ROOT / path).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
pages = set()
for title, _, _, _ in PAGES:
    if title.startswith("Module:"):
        cont = {}
        while True:
            got = w._call({"action": "query", "list": "embeddedin", "eititle": title, "eilimit": "500",
                           "einamespace": "0", **cont})
            pages |= {p["title"] for p in got["query"]["embeddedin"]}
            if "continue" not in got:
                break
            cont = got["continue"]
# Module:GameTable is embedded on the item pages through Module:ItemUsedIn's
# use of T.name, which this batch does not change; its articles are the ones
# that draw tables.
pages = sorted(p for p in pages)
purged = 0
for at in range(0, len(pages), 20):
    w._call({"action": "purge", "titles": "|".join(pages[at:at + 20])}, post=True)
    purged += len(pages[at:at + 20])
print("purged", purged)
