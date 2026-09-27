"""How many red links the Slab switch *adds*, as against the ones already there.

Read-only. The page renders every row as a link today, so a name of theirs with
no page is already red -- switching to our table cannot be blamed for those.
"""

from __future__ import annotations

import json
import pathlib
import sys

# the main checkout first, so THIS tree lands in front of it: the worktree is
# the code under test and importing the other one measures the wrong thing.
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

theirs: set[str] = set()
at = 0
while True:
    body = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "SlabOrder",
        "fields": "Item=item,Number=number", "limit": "500", "offset": str(at),
    })
    rows = body.get("cargoquery", [])
    if not rows:
        break
    for row in rows:
        found = row["title"]
        theirs.add(str(found.get("item") or "").strip())
    at += len(rows)
theirs.discard("")
print(f"their SlabOrder holds {len(theirs):,} names")

red = set(json.loads(pathlib.Path(".claude/scratch/slab_red_links.json").read_text())["red"])
print(f"our Slab would show {len(red):,} red links")
already = red & theirs
print(f"  already red on the page today : {len(already):,}")
print(f"  ADDED by the switch           : {len(red - theirs):,}")
print()
print("added, sampled:", sorted(red - theirs)[:12])
