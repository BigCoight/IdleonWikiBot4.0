"""The same comparison, with our sub-tables followed through.

The first pass compared direct drops only and the wiki had 660 pairs we did
not. The wiki appears to flatten a monster's sub-tables into its own list,
multiplying the chances down the chain -- which is where its very small rates
come from. If that is what it does, following ours the same way should close
most of the gap, and the rates should still agree.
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


def load(p): return json.loads(p.read_text(encoding="utf-8"))
def tidy(s):
    return re.sub(r"\s+", " ", html.unescape(s or "").replace("\u2019", "'")).strip().casefold()


items = load(REPO / "Item/ItemRepo.json")
named = {k: tidy(str(one.get("displayName") or "")) for k, one in items.items()}
tables = load(REPO / "Enemies/EnemyTableRepo.json")
subs = load(REPO / "Enemies/DropTableRepo.json")


def walk(drops, chance=1.0, depth=0, seen=()):
    """Every item a drop list yields, following sub-tables and multiplying."""
    for drop in drops:
        key = str(drop.get("item") or "")
        odds = float(drop.get("chance") or 0)
        if not key or drop.get("kind") == "Coin":
            continue
        if key in subs and key not in seen and depth < 6:
            yield from walk(subs[key].get("drops", []), chance * odds, depth + 1, seen + (key,))
        elif key not in subs:
            yield named.get(key, tidy(key)), chance * odds


ours: dict[tuple[str, str], float] = {}
for one in tables.values():
    monster = tidy(str(one.get("displayName") or ""))
    if not monster:
        continue
    for item, odds in walk(one.get("drops", [])):
        if item:
            ours[(monster, item)] = max(ours.get((monster, item), 0.0), odds)

theirs: dict[tuple[str, str], float] = {}
for row in load(HERE / "NormalDropTables.json"):
    monster, item = tidy(row.get("DropSource")), tidy(row.get("DroppedItem"))
    if not monster or not item:
        continue
    try:
        theirs[(monster, item)] = float(row.get("DropRate") or 0)
    except ValueError:
        theirs[(monster, item)] = 0.0

shared = {m for m, _ in ours} & {m for m, _ in theirs}
print(f"ours now {len(ours):,} pairs (was 1,056 without following sub-tables)")
print(f"theirs   {len(theirs):,} pairs")
print(f"{len(shared):,} monsters both describe\n")

both = agree = differ = 0
only_ours = only_theirs = 0
worst = []
for (monster, item), rate in ours.items():
    if monster not in shared:
        continue
    if (monster, item) in theirs:
        both += 1
        yours = theirs[(monster, item)]
        if rate and yours:
            ratio = max(rate, yours) / min(rate, yours)
            if ratio < 1.02:
                agree += 1
            else:
                differ += 1
                worst.append((ratio, monster, item, rate, yours))
    else:
        only_ours += 1
for key in theirs:
    if key[0] in shared and key not in ours:
        only_theirs += 1

print(f"pairs both have: {both:,}   {agree:,} agree on the rate, {differ:,} differ")
print(f"only ours:   {only_ours:,}")
print(f"only theirs: {only_theirs:,}   (was 660 before following sub-tables)")
worst.sort(reverse=True)
print("\nwidest rate disagreements:")
for ratio, monster, item, mine, yours in worst[:8]:
    print(f"   x{ratio:>7,.1f}  {monster} -> {item}: ours {mine:g}, theirs {yours:g}")
