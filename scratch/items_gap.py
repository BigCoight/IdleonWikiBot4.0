"""Why our item table is bigger than the wiki's, by family rather than in total.

Read-only. Their `Items` is filled from item pages, so it holds what has a page
and ours holds what the game defines. The difference is the interesting part.
"""

from __future__ import annotations

import collections
import pathlib
import re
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

theirs: set[str] = set()
at = 0
while True:
    body = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "Items",
        "fields": "_pageName=page", "limit": "500", "offset": str(at),
    })
    rows = body.get("cargoquery", [])
    if not rows:
        break
    for row in rows:
        theirs.add(str(row["title"]["page"]).strip())
    at += len(rows)
print(f"their Items: {len(theirs):,} pages")

source = Source.for_version(Version("1.21", sections_root=ROOT))
items = source.repo(ItemRepo)
ours = {key: source.item_name(key) for key, _ in items.items()}
print(f"ours       : {len(ours):,} items, {len(set(ours.values())):,} distinct names")

missing = {k: n for k, n in ours.items() if n not in theirs}
print(f"\nours with no page in their Items: {len(missing):,}")

def family(key: str) -> str:
    return re.sub(r"\d+", "", key).rstrip("_") or key

groups = collections.Counter(family(k) for k in missing)
print("\nby internal-name family, top 25:")
for stem, count in groups.most_common(25):
    sample = next(n for k, n in missing.items() if family(k) == stem)
    print(f"  {count:5}  {stem:24} e.g. {sample!r}")

slab = {k for k, v in items.items() if (v.slab_order or -1) >= 0}
print(f"\nof the {len(missing):,}: {sum(1 for k in missing if k in slab):,} are in the Slab, "
      f"{sum(1 for k in missing if k not in slab):,} are not")
