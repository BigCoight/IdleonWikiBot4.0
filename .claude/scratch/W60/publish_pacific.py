"""Pacific dates on the Pet Mart and Tournament data pages, and the Tournament module's headings.

    python .claude/scratch/W60/publish_pacific.py [--go]

Each data page is the live JSON with only the date fields (and, on the Tournament page, the two column
headings) taken from the new build. The module's two headings are replaced on the live text.
"""
import glob
import json
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

GO = "--go" in sys.argv
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
DATES = {"date", "firstDate", "lastDate", "last", "since", "first", "end", "start"}


def revid(title: str) -> int:
    g = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(g["query"]["pages"].values()))["revisions"][0]["revid"])


def diffs(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(a) | set(b):
            diffs(a.get(k), b.get(k), path + [k], out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            diffs(x, y, path + [i], out)
    elif a != b:
        out.append((path, b))


def put(root, path, value):
    for key in path[:-1]:
        root = root[key]
    root[path[-1]] = value


plans = {}
for title, name, heads in (("Module:PetMart/data.json", "PetMart", False), ("Module:Tournament/data.json", "Tournament", True)):
    live = json.loads(w.read(title) or "")
    fresh = json.load(open(glob.glob(f"generated/exported/1.22/wiki/{name}-data*.json")[0], encoding="utf8"))
    out = []
    diffs(live, fresh, [], out)
    new = json.loads(json.dumps(live))
    kept = skipped = 0
    for path, value in out:
        if path[-1] in DATES or (heads and path[-1] == "head" and "columns" in path):
            put(new, path, value)
            kept += 1
        else:
            skipped += 1
    print(title, "revid", revid(title), "date/heading fields changed:", kept, "other differences left alone:", skipped)
    plans[title] = (new, revid(title))
module = (w.read("Module:Tournament") or "").replace("\r\n", "\n")
old1, old2 = "head = 'Start (UTC)'", "head = 'End (UTC)'"
assert module.count(old1) == 1 and module.count(old2) == 1
new_module = module.replace(old1, "head = 'Start (Pacific)'").replace(old2, "head = 'End (Pacific)'")
module_rev = revid("Module:Tournament")
print("Module:Tournament revid", module_rev, len(module), "->", len(new_module))
if GO:
    for title, (new, rev) in plans.items():
        if revid(title) != rev:
            raise SystemExit(f"{title} moved")
        w.edit(title, json.dumps(new, indent="\t", ensure_ascii=False), "Dates and times in Pacific time, the game's day")
        assert json.loads(w.read(title) or "") == new
        print("saved", title)
    if revid("Module:Tournament") != module_rev:
        raise SystemExit("module moved")
    w.edit("Module:Tournament", new_module, "Season columns: Pacific time")
    saved = (w.read("Module:Tournament") or "").replace("\r\n", "\n")
    assert saved.strip() == new_module.strip()
    open("wiki/Module_Tournament.lua", "w", encoding="utf8", newline="").write(saved)
    print("saved Module:Tournament")
    pages = ["Tournament", "Tournament/Raids", "Tournament/Leaderboards", "Pet Mart", "Pet Mart/History"]
    w.purge(pages + w.embedded_in("Module:Tournament") + w.embedded_in("Module:PetMart"))
