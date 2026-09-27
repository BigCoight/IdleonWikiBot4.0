"""For each non-drop kind, which column is a wiki page more often. Read-only."""

from __future__ import annotations

import collections
import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
EXPORT = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/exported/1.21/wiki/ItemSource-data.json"
)
BATCH = 50

rows = [one for one in json.loads(EXPORT.read_text(encoding="utf-8"))["sources"]
        if one.get("kind") != "Drop"]

candidates: set[str] = set()
for one in rows:
    for field in ("name", "reference", "page"):
        got = (one.get(field) or "").strip()
        if got:
            candidates.add(got.split("#", 1)[0])

wanted = sorted(one for one in candidates if len(one) < 250)
exists: dict[str, bool] = {}
for start in range(0, len(wanted), BATCH):
    query = WIKI._call({
        "action": "query", "format": "json", "prop": "info",
        "titles": "|".join(wanted[start : start + BATCH]),
    })["query"]
    back = {one["to"]: one["from"] for one in query.get("normalized", [])}
    for page in query["pages"].values():
        title = page["title"]
        exists[back.get(title, title)] = "missing" not in page

def is_page(value: str) -> bool:
    value = (value or "").strip().split("#", 1)[0]
    return bool(value) and bool(exists.get(value))

tally: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
for one in rows:
    kind = one.get("kind", "")
    tally[kind]["rows"] += 1
    for field in ("name", "reference", "page"):
        if is_page(one.get(field, "")):
            tally[kind][field] += 1

print(f"{len(rows):,} non-drop rows, {len(wanted):,} distinct candidate titles\n")
print(f"{'kind':13} {'rows':>6} {'name':>7} {'reference':>10} {'page':>6}")
for kind, counts in sorted(tally.items(), key=lambda x: -x[1]["rows"]):
    print(f"{kind:13} {counts['rows']:6,} {counts['name']:7,} "
          f"{counts['reference']:10,} {counts['page']:6,}")

print("\nspot checks:")
for one in ("YumYum Grotto", "Alpine Suppliers", "Omar Da Ogar", "Hoggindaz",
            "Dewdrop Bronze Chest", "Kelp Forest", "Small Fish"):
    print(f"    {'page' if exists.get(one) else 'NOT '}  {one}")
