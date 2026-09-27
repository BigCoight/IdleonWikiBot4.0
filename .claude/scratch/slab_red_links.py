"""How many red links the Slab grows if it lists every item the game does.

Read-only. Asks the wiki whether each Slab name has a page, in batches of 50,
with `prop=info` rather than the page text -- existence is the whole question
and 1,926 pages of wikitext is not worth pulling to answer it.
"""

from __future__ import annotations

import collections
import json
import pathlib
import sys

# the main checkout first, so THIS tree lands in front of it: the worktree is
# the code under test and importing the other one measures the wrong thing.
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
BATCH = 50
EXPORT = pathlib.Path(".claude/scratch/exported/1.21/repo/Item/ItemRepo.json")

items = json.loads(EXPORT.read_text(encoding="utf-8"))
slab = {k: v for k, v in items.items() if v.get("slabOrder") is not None}

by_name: dict[str, list[str]] = collections.defaultdict(list)
for key, one in slab.items():
    by_name[one["displayName"]].append(key)

names = sorted(by_name)
print(f"{len(slab):,} Slab items under {len(names):,} distinct names")

exists: dict[str, bool] = {}
for at in range(0, len(names), BATCH):
    chunk = names[at : at + BATCH]
    answer = WIKI._call(
        {"action": "query", "format": "json", "titles": "|".join(chunk),
         "prop": "info"}
    )
    query = answer["query"]
    # the wiki answers under its own normalised spelling, so map back
    back = {one["to"]: one["from"] for one in query.get("normalized", [])}
    for page in query["pages"].values():
        title = page["title"]
        exists[back.get(title, title)] = "missing" not in page
    print(f"  asked {min(at + BATCH, len(names)):,}/{len(names):,}", flush=True)

unasked = [n for n in names if n not in exists]
red = sorted(n for n in names if not exists.get(n, False))
print()
print(f"pages that exist : {sum(1 for n in names if exists.get(n)):,}")
print(f"RED LINKS        : {len(red):,}")
if unasked:
    print(f"titles the wiki refused: {len(unasked)} -> {unasked[:10]}")

fams = collections.Counter()
for name in red:
    for key in by_name[name]:
        stem = "".join(c for c in key if not c.isdigit()).rstrip("_")
        fams[stem] += 1
print()
print("red links by internal-name family:")
for stem, count in fams.most_common(30):
    print(f"  {count:5}  {stem}")

pathlib.Path(".claude/scratch/slab_red_links.json").write_text(
    json.dumps({"red": {n: by_name[n] for n in red}}, indent=1), encoding="utf-8"
)
print(f"\nwrote scratch/slab_red_links.json")
