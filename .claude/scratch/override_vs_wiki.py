"""The bot's hand-written sources against the wiki's own, item by item.

`overrides/tables/custom_sources.toml` is transcribed from the wiki, and the
wiki still records the same thing in {{Sources/datarow}}. This says how much of
the override the wiki already covers, which decides whether the rows move to the
new table or simply stop being published. Read-only.
"""

from __future__ import annotations

import collections
import html as H
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import written_source  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def ask(tables: str, fields: str, where: str = ""):
    out, at = [], 0
    while True:
        got = WIKI._call({"action": "cargoquery", "format": "json", "tables": tables,
                          "fields": fields, "where": where, "limit": "500",
                          "offset": str(at)})
        rows = [one["title"] for one in got.get("cargoquery", [])]
        out += rows
        at += len(rows)
        if len(rows) < 500:
            return out


# What the bot publishes from the override, by item name.
got = WIKI._call({"action": "cargoquery", "format": "json",
                  "tables": "ItemSourceData,ItemData",
                  "join_on": "ItemSourceData.Item=ItemData.InternalName",
                  "fields": "ItemData.Name=Name,ItemSourceData.SourceName=Source",
                  "where": "ItemSourceData.Origin='overrides/tables/custom_sources.toml'",
                  "limit": "500"})
mine = [one["title"] for one in got.get("cargoquery", [])]
by_item: dict[str, set[str]] = collections.defaultdict(set)
for one in mine:
    by_item[H.unescape(one["Name"] or "")].add(H.unescape(one["Source"] or ""))
print(f"the override publishes {len(mine)} rows over {len(by_item)} items")

# What the wiki's own calls say, by item name.
carriers = WIKI._call({"action": "query", "format": "json", "list": "embeddedin",
                       "eititle": "Template:Sources/datarow", "einamespace": "0",
                       "eilimit": "500"})["query"]["embeddedin"]
theirs: dict[str, set[str]] = collections.defaultdict(set)
for one in sorted(carriers, key=lambda o: o["title"]):
    text = WIKI.read(one["title"])
    if text is None:
        continue
    for row in written_source.written_on(one["title"], text):
        theirs[row.item].add(row.values.get("Source") or one["title"])
print(f"the wiki's calls cover {len(theirs)} items\n")

covered = [one for one in by_item if one in theirs]
uncovered = sorted(one for one in by_item if one not in theirs)
print(f"  {len(covered):>4} of the override's items the wiki also records")
print(f"  {len(uncovered):>4} it records and the wiki does not")
if uncovered:
    print("\n  items only the override has:")
    for name in uncovered[:20]:
        print(f"     {name:34} {sorted(by_item[name])}")
    if len(uncovered) > 20:
        print(f"     ... and {len(uncovered) - 20} more")
