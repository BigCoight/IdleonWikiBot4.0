"""Replace the live Pet Mart data page's bundles table, and the Gem Shop's bundles intro line.

    python .claude/scratch/W60/update_bundles.py [--go]
"""
import json
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

GO = "--go" in sys.argv
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def revid(title: str) -> int:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


DATA, GEM = "Module:PetMart/data.json", "Gem Shop"
base = {DATA: revid(DATA), GEM: revid(GEM)}
live = json.loads(w.read(DATA) or "")
fresh = json.load(open("generated/exported/1.22/wiki/PetMart-data.json", encoding="utf8"))
new = json.loads(json.dumps(live))
new["_tables"]["bundles"] = fresh["_tables"]["bundles"]
assert [k for k in new["_tables"] if k != "bundles"] == [k for k in live["_tables"] if k != "bundles"]
assert all(new["_tables"][k] == live["_tables"][k] for k in live["_tables"] if k != "bundles")
old_rows, new_rows = live["_tables"]["bundles"]["rows"], new["_tables"]["bundles"]["rows"]
print(f"bundles: {len(old_rows)} -> {len(new_rows)} rows; added {[r['bundle'] for r in new_rows if r['bundle'] not in {o['bundle'] for o in old_rows}]}")
gem = (w.read(GEM) or "").replace("\r\n", "\n")
old = "offers one of these at a time, in this order, skipping a bundle whose pet the account owns or whose pack it has bought."
assert gem.count(old) == 1
gem_new = gem.replace(old, old + " A bundle with no order is not on the server's list of the bundles it offers.", 1)
print(base)
if GO:
    for title, text, summary in ((DATA, json.dumps(new, indent="\t", ensure_ascii=False), "Pet Mart bundles: the Glowing Pack added"),
                                 (GEM, gem_new, "Pet Mart Bundles: a bundle with no order")):
        if revid(title) != base[title]:
            raise SystemExit(f"{title} moved")
        w.edit(title, text, summary)
        saved = w.read(title) or ""
        assert (json.loads(saved) == new) if title == DATA else (saved.replace("\r\n", "\n").strip() == text.strip())
        print("saved", title)
    w.purge([GEM, "Pet Mart"] + w.embedded_in("Module:PetMart"))
