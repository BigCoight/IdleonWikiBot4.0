"""Which Slab items have a picture under the name the grid would ask for.

The grid renders [[File:<Name>.png]] per cell, so a name with no file is a
broken image where the current page has one. Read-only.
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.item.item_repo import ItemRepo  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

WIKI = Wiki(DEFAULT_API)
ROOT = pathlib.Path(
    r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections"
)
BATCH = 50

source = Source.for_version(Version("1.21", sections_root=ROOT))
items = source.repo(ItemRepo)
slab = {k: source.item_name(k) for k, v in items.items() if v.slab_order is not None}
wanted = sorted({f"File:{name}.png" for name in slab.values()})
print(f"{len(slab):,} Slab items, {len(wanted):,} distinct picture names")

exists: dict[str, bool] = {}
for at in range(0, len(wanted), BATCH):
    query = WIKI._call({
        "action": "query", "format": "json", "prop": "imageinfo",
        "titles": "|".join(wanted[at : at + BATCH]),
    })["query"]
    back = {one["to"]: one["from"] for one in query.get("normalized", [])}
    for page in query["pages"].values():
        title = page["title"]
        exists[back.get(title, title)] = "missing" not in page

missing = sorted(one for one in wanted if not exists.get(one, False))
print(f"  pictures that exist : {len(wanted) - len(missing):,}")
print(f"  MISSING             : {len(missing):,}")
print()
for one in missing[:25]:
    print(f"    {one}")
if len(missing) > 25:
    print(f"    ... and {len(missing) - 25:,} more")
pathlib.Path(".claude/scratch/slab_missing_images.txt").write_text(
    "\n".join(missing), encoding="utf-8"
)
