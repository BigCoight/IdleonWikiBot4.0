"""Our drop derivation against the wiki's drop tables, on monster and item.

The name comparison could not adjudicate anything, because the two sides name
sources at different granularities. This one does not depend on how either
renders a source: it compares (monster, item) pairs, and where both have a pair
it compares the rate. A rate is a number both sides computed from the same
game, so a disagreement there is a disagreement about the game.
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

#: ours: (monster, item) -> chance, direct drops only, which is what the wiki's
#: NormalDropTables holds a row for. Sub-tables are a row of their own there.
ours: dict[tuple[str, str], float] = {}
for one in tables.values():
    monster = tidy(str(one.get("displayName") or ""))
    if not monster:
        continue
    for drop in one.get("drops", []):
        key = str(drop.get("item") or "")
        if drop.get("kind") in ("Coin", "SubTable") or not key:
            continue
        item = named.get(key, tidy(key))
        if item:
            ours[(monster, item)] = float(drop.get("chance") or 0)

theirs: dict[tuple[str, str], float] = {}
for row in load(HERE / "NormalDropTables.json"):
    monster, item = tidy(row.get("DropSource")), tidy(row.get("DroppedItem"))
    if not monster or not item:
        continue
    try:
        theirs[(monster, item)] = float(row.get("DropRate") or 0)
    except ValueError:
        theirs[(monster, item)] = 0.0

print(f"ours:   {len(ours):,} (monster, item) pairs across {len({m for m, _ in ours}):,} monsters")
print(f"theirs: {len(theirs):,} pairs across {len({m for m, _ in theirs}):,} monsters\n")

#: only monsters BOTH sides know about, or the comparison measures coverage
#: rather than correctness
mine_monsters = {m for m, _ in ours}
their_monsters = {m for m, _ in theirs}
shared = mine_monsters & their_monsters
print(f"{len(shared):,} monsters both sides describe "
      f"({len(mine_monsters - their_monsters):,} only ours, "
      f"{len(their_monsters - mine_monsters):,} only theirs)\n")

both = agree = differ = 0
only_ours: Counter[str] = Counter()
only_theirs: Counter[str] = Counter()
worst: list[tuple[float, tuple[str, str], float, float]] = []
for (monster, item), rate in ours.items():
    if monster not in shared:
        continue
    if (monster, item) in theirs:
        both += 1
        yours = theirs[(monster, item)]
        if rate == 0 or yours == 0:
            continue
        ratio = max(rate, yours) / min(rate, yours)
        if ratio < 1.02:
            agree += 1
        else:
            differ += 1
            worst.append((ratio, (monster, item), rate, yours))
    else:
        only_ours[monster] += 1
for (monster, item) in theirs:
    if monster in shared and (monster, item) not in ours:
        only_theirs[monster] += 1

print(f"pairs both sides have, for shared monsters: {both:,}")
print(f"   {agree:,} agree on the rate to within 2%")
print(f"   {differ:,} do not")
print(f"pairs only we have:   {sum(only_ours.values()):,}")
print(f"pairs only they have: {sum(only_theirs.values()):,}")

worst.sort(reverse=True)
print("\nthe widest rate disagreements:")
for ratio, (monster, item), mine, yours in worst[:10]:
    print(f"   x{ratio:>9,.1f}  {monster} -> {item}: ours {mine:g}, theirs {yours:g}")
