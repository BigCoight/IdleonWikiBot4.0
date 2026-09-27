"""Would routing a drop's name through the renderer make it a wiki page?

`Source.enemy_name` applies the wiki's own naming -- the overrides table and
`chest_name` -- where the exported `name` column carries the game's. This asks,
for every Drop row, what each spelling resolves to and which of the two is a
page. Read-only.
"""

from __future__ import annotations

import collections
import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

WIKI = Wiki(DEFAULT_API)
EXPORT = pathlib.Path(
    r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\exported\1.21\wiki\ItemSource-data.json"
)
BATCH = 50

rows = json.loads(EXPORT.read_text(encoding="utf-8"))["sources"]
print(f"{len(rows):,} exported source rows")

SECTIONS = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections"
)
source = Source.for_version(Version("1.21", sections_root=SECTIONS))

shipped: collections.Counter[str] = collections.Counter()
wiki: collections.Counter[str] = collections.Counter()
pairs: dict[str, str] = {}
noref = 0
for one in rows:
    if one.get("kind") != "Drop":
        continue
    was = (one.get("name") or "").strip()
    ref = (one.get("reference") or "").strip()
    if not ref:
        noref += 1
        continue
    now = source.enemy_name(ref).strip()
    shipped[was] += 1
    wiki[now] += 1
    pairs[was] = now

print(f"  Drop rows with a reference : {sum(shipped.values()):,} ({noref} without)")
print(f"  distinct shipped names     : {len(shipped):,}")
print(f"  distinct renderer names    : {len(wiki):,}")
print(f"  rows the renderer respells : "
      f"{sum(count for was, count in shipped.items() if pairs[was] != was):,}")

wanted = sorted(set(shipped) | set(wiki))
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

def score(counts: collections.Counter[str]) -> tuple[int, int]:
    good = sum(count for one, count in counts.items() if exists.get(one))
    return good, sum(counts.values()) - good

for label, counts in (("shipped name", shipped), ("renderer name", wiki)):
    good, bad = score(counts)
    print(f"\n  {label:14}: {good:5,} rows link to a page, {bad:5,} do not")

print("\nnames the renderer changed, and whether that fixed the link:")
seen = 0
for was, now in sorted(pairs.items()):
    if was == now:
        continue
    seen += 1
    if seen <= 15:
        mark = f"{'page' if exists.get(was) else 'red '} -> {'page' if exists.get(now) else 'red '}"
        print(f"    {mark}  {was}  =>  {now}")
print(f"    ... {seen} respelt in total")

print("\nrenderer names that are still not pages, most rows first:")
left = [(count, one) for one, count in wiki.items() if not exists.get(one)]
for count, one in sorted(left, reverse=True)[:20]:
    print(f"    {count:5,}  {one}")
print(f"    {len(left):,} distinct, {sum(c for c, _ in left):,} rows")
