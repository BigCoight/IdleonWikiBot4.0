"""The rows the renderer respells the wrong way, in full. Read-only."""

from __future__ import annotations

import collections
import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

EXPORT = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/exported/1.21/wiki/ItemSource-data.json"
)
SECTIONS = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections"
)

rows = json.loads(EXPORT.read_text(encoding="utf-8"))["sources"]
source = Source.for_version(Version("1.21", sections_root=SECTIONS))

blank = collections.Counter()
look = collections.defaultdict(collections.Counter)
for one in rows:
    if one.get("kind") != "Drop":
        continue
    was = (one.get("name") or "").strip()
    ref = (one.get("reference") or "").strip()
    now = source.enemy_name(ref).strip()
    if not was:
        blank[ref] += 1
    if now in {"GrasslandsBoss", "Boss6", "EfauntArm"}:
        look[now][(ref, was, one.get("namedBy", ""))] += 1

print("Drop rows whose exported name is empty:")
for ref, count in blank.most_common(10):
    print(f"    {count:4}  reference={ref!r}  renderer={source.enemy_name(ref)!r}")
print(f"    {sum(blank.values())} rows, {len(blank)} references\n")

for name, seen in look.items():
    print(f"{name}:")
    for (ref, was, by), count in seen.most_common(5):
        print(f"    {count:4}  reference={ref!r}  shipped={was!r}  namedBy={by!r}")
