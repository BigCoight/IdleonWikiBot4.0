"""The 126 gaps, split by whether the WIKI derives its answer or was told it.

The first triage sorted them by the name the wiki shows, which was wrong: that
name can come from a hand-written `ExtraSourceData` row. An item the wiki only
knows because somebody typed it is not a gap in our derivation -- it is a thing
the game's files do not say, and no route will ever reach it.
"""

from __future__ import annotations

import html
import json
import pathlib
import re
from collections import Counter

HERE = pathlib.Path(__file__).parent / "wiki_tables"
REPO = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/exported/1.21/repo"
)


def load(path): return json.loads(path.read_text(encoding="utf-8"))
def tidy(s):
    return re.sub(r"\s+", " ", html.unescape(s or "").replace("\u2019", "'")).strip().casefold()


sources = load(REPO / "Item/Sources/SourceRepo.json")
items = load(REPO / "Item/ItemRepo.json")
with_sources = {tidy(one["displayName"]) for one in sources.values() if one.get("displayName")}
known = {tidy(one.get("displayName") or "") for one in items.values()}
known.discard("")

family = {}
for table in ("Items", "Cards", "Stamps", "Fishing_Accessories"):
    for one in load(HERE / f"{table}.json"):
        family.setdefault(tidy(one["name"]), table)

blob = {tidy(one["Item"]): html.unescape(one["SourcesList"] or "")
        for one in load(HERE / "ItemSources.json")}
manual = {tidy(one["Item"]) for one in load(HERE / "ExtraSourceData.json")}

gaps = [k for k, v in blob.items()
        if k not in with_sources and k in known and family.get(k) == "Items"
        and "Unobtainable" not in v]
print(f"{len(gaps)} gaps -- items we know, derived no source for, the wiki calls obtainable\n")

typed = [one for one in gaps if one in manual]
derived = [one for one in gaps if one not in manual]
print(f"  {len(typed):>4} the wiki also knows only by hand  -> manual for good, no route reaches these")
print(f"  {len(derived):>4} the wiki DERIVES from its own tables -> these are ours to close\n")

def named(rows):
    count = Counter()
    for one in rows:
        for link in re.findall(r"\[\[([^\]|]+)", blob.get(one, "")):
            count[link.split("#")[0]] += 1
    return count

print("what the wiki names for the ones it DERIVES -- the real target list:")
for name, n in named(derived).most_common(16):
    print(f"   {n:>4}  {name}")
print(f"\n   examples: {sorted(derived)[:10]}")
