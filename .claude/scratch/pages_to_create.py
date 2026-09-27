"""How many item pages the Slab rule would have us create.

The rule, 2026-09-08: every item in the Slab gets a page. So the answer is the
Slab items whose wiki title has no page. Two things are reported beside it
rather than folded into it, because neither is a page to create:

  * a title that EXISTS but is about a different item that shares the name.
    Not a red link -- a silently wrong one, which is worse.
  * a title that is the item's internal id. That is not automatically a fault:
    `Peanut`, `Cash` and `Orblet` are named exactly what their id says.

Read-only: `prop=info` per title, 50 at a time.
"""

from __future__ import annotations

import collections
import pathlib
import sys

# the main checkout first, so THIS tree lands in front of it: the worktree is
# the code under test and importing the other one measures the wrong thing.
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.item.item_repo import ItemRepo  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

WIKI = Wiki(DEFAULT_API)
ROOT = pathlib.Path(r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections")
BATCH = 50

source = Source.for_version(Version("1.21", sections_root=ROOT))
items = source.repo(ItemRepo)
title = {key: source.item_name(key) for key, _ in items.items()}
slab = {k for k, v in items.items() if v.slab_order is not None}

wanted = sorted({title[k] for k in slab})
exists: dict[str, bool] = {}
for at in range(0, len(wanted), BATCH):
    query = WIKI._call({
        "action": "query", "format": "json", "prop": "info",
        "titles": "|".join(wanted[at : at + BATCH]),
    })["query"]
    back = {one["to"]: one["from"] for one in query.get("normalized", [])}
    for page in query["pages"].values():
        found = page["title"]
        exists[back.get(found, found)] = "missing" not in page

create = sorted((k for k in slab if not exists.get(title[k], False)), key=lambda k: title[k])
print(f"Slab items                 : {len(slab):,}")
print(f"distinct titles among them : {len(wanted):,}   (one each, no two share)")
print(f"title already has a page   : {len(slab) - len(create):,}")
print(f"PAGES TO CREATE            : {len(create):,}")

outside: dict[str, list[str]] = collections.defaultdict(list)
for key in title:
    if key not in slab:
        outside[title[key]].append(key)
wrong = [
    (k, title[k], outside[title[k]])
    for k in slab
    if title[k] in outside and exists.get(title[k])
]
plain = [one for one in wrong if not all("Replica" in o for o in one[2])]
print()
print(f"titles shared with a non-Slab item, page existing : {len(wrong):,}")
print(f"  the non-Slab twin is a Replica                  : {len(wrong) - len(plain):,}")
print(f"  anything else -- to be decided by reading       : {len(plain):,}")
for key, name, others in sorted(plain, key=lambda o: o[1]):
    print(f"    slab {key:22} -> {name!r:18} also wanted by {others[0]}"
          f"{f' (+{len(others) - 1} more)' if len(others) > 1 else ''}")
print("  A SHARED TITLE IS NOT A WRONG LINK. Which item the page is about is")
print("  settled below, by reading it.")

named_as_id = sorted(k for k in slab if title[k] == k)
print()
print(f"Slab items whose title is their id: {len(named_as_id)} -> {named_as_id}")
print(f"  of those, needing a page: {sorted(k for k in create if title[k] == k)}")

pathlib.Path(".claude/scratch/pages_to_create.tsv").write_text(
    "\n".join(f"{k}\t{title[k]}" for k in create), encoding="utf-8"
)
print(f"\nwrote scratch/pages_to_create.tsv ({len(create)} rows)")


# ---------------------------------------------------------------------------
# Which item is each shared page actually about?
#
# A shared title is not a wrong link. The page may well be about the Slab item,
# and for 62 of 64 it is. Deciding needs the page read rather than the title
# compared: `{{InfoItem}}` carries `sellprice`, `level` and `weaponpower`, and
# those separate a dungeon copy from the item it copies.
import re  # noqa: E402

def infobox(text: str) -> dict[str, str]:
    return {
        k: v.strip()
        for k, v in re.findall(r"\|(\w+)\s*=\s*([^\n|]*)", text or "")
    }

def fingerprint(key: str) -> tuple[str, str, str]:
    row = items.get(key)
    held = row.specific.model_dump(by_alias=True) if row and row.specific else {}
    return (
        str(held.get("sellPrice") or ""),
        str(held.get("levelReqToEquip") or ""),
        str(held.get("weaponPower") or ""),
    )

print("\n--- which item is each shared page about? ---")
pages = {}
titles = [name for _key, name, _others in wrong]
for at in range(0, len(titles), BATCH):
    pages.update(WIKI.read_many(titles[at : at + BATCH]))

mismatch = []
for key, name, others in wrong:
    box = infobox(pages.get(name) or "")
    theirs = (box.get("sellprice", ""), box.get("level", ""), box.get("weaponpower", ""))
    mine = fingerprint(key)
    if theirs[0] and mine[0] and theirs[0] != mine[0]:
        rival = next((o for o in others if fingerprint(o)[0] == theirs[0]), None)
        if rival is not None:
            mismatch.append((key, name, rival, mine[0], theirs[0]))

print(f"shared titles whose page describes the OTHER item: {len(mismatch)}")
for key, name, rival, mine_sell, page_sell in mismatch:
    print(f"    {name!r}: page sells for {page_sell}, which is {rival}; "
          f"the Slab item {key} sells for {mine_sell}")
