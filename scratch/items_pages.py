"""How many of our items have a page at all -- asked of the wiki, not of a table.

`Items` is filled by `{{InfoItem}}` only, so cards and stamps are absent from it
while having pages of their own. Comparing against it measures which infobox a
page uses. Comparing against page existence measures what we are actually
claiming: an item the wiki has never written about.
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
BATCH = 50

source = Source.for_version(Version("1.21", sections_root=ROOT))
items = source.repo(ItemRepo)
ours = {key: source.item_name(key) for key, _ in items.items()}
names = sorted(set(ours.values()))
print(f"{len(ours):,} items under {len(names):,} distinct wiki names")

exists: dict[str, bool] = {}
for at in range(0, len(names), BATCH):
    chunk = names[at : at + BATCH]
    query = WIKI._call({
        "action": "query", "format": "json", "prop": "info",
        "titles": "|".join(chunk),
    })["query"]
    back = {one["to"]: one["from"] for one in query.get("normalized", [])}
    for page in query["pages"].values():
        title = page["title"]
        exists[back.get(title, title)] = "missing" not in page

have = {k for k, n in ours.items() if exists.get(n)}
none = {k: n for k, n in ours.items() if not exists.get(n)}
print(f"  items whose name has a page : {len(have):,}")
print(f"  items with NO page          : {len(none):,}")

slab = {k for k, v in items.items() if (v.slab_order or -1) >= 0}
print(f"\n  of those with no page: {sum(1 for k in none if k in slab):,} in the Slab, "
      f"{sum(1 for k in none if k not in slab):,} outside it")

def family(key: str) -> str:
    return re.sub(r"\d+", "", key).rstrip("_") or key

print("\nno page, by family (top 20):")
for stem, count in collections.Counter(family(k) for k in none).most_common(20):
    sample = next(n for k, n in none.items() if family(k) == stem)
    mark = "slab" if any(k in slab for k in none if family(k) == stem) else "    "
    print(f"  {count:5}  {mark}  {stem:22} e.g. {sample!r}")
