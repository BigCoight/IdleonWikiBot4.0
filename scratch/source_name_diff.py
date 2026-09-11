"""What the renderer fix changes, row by row, against the published export."""

from __future__ import annotations

import collections
import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.data_pages import item_source_data  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

EXPORT = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/exported/1.21/wiki/ItemSource-data.json"
)
SECTIONS = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections"
)

was = json.loads(EXPORT.read_text(encoding="utf-8"))["sources"]
source = Source.for_version(Version("1.21", sections_root=SECTIONS))
now = json.loads(item_source_data(source, "1.21").text)["sources"]

print(f"before {len(was):,} rows, after {len(now):,} rows")
if len(was) != len(now):
    print("  ROW COUNT CHANGED -- stop and look")

by_key = {(one["item"], one["ordering"]): one for one in was}
changed: collections.Counter[tuple[str, str]] = collections.Counter()
other = 0
pages: collections.Counter[tuple[str, str]] = collections.Counter()
for one in now:
    before = by_key.get((one["item"], one["ordering"]))
    if before is None:
        print("  new key", one["item"], one["ordering"])
        continue
    for field in set(before) | set(one):
        if before.get(field) != one.get(field):
            if field == "name":
                changed[(before.get("name", ""), one.get("name", ""))] += 1
            elif field == "page":
                pages[(before.get("page", ""), one.get("page", ""))] += 1
            else:
                other += 1
                if other <= 5:
                    print(f"  UNEXPECTED {field}: {before.get(field)!r} -> {one.get(field)!r}")

print(f"\n{sum(changed.values()):,} rows have a new name, "
      f"{len(changed)} distinct respellings")
for (a, b), count in sorted(changed.items(), key=lambda x: -x[1]):
    print(f"    {count:5,}  {a!r}  ->  {b!r}")
print(f"\n{other} changes to any other column (expected 0)")
