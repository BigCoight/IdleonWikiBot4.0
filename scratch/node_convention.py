"""What the live item pages write for the sources we cannot link. Read-only.

For each unlinkable source, take an item it drops and read that page's own
drop table. The source we want is the row whose quantity and chance match ours,
so the wiki's own words for it can be read off rather than guessed.
"""

from __future__ import annotations

import collections
import html
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)
WANTED = {
    "Small Fish", "Medium Fish", "Large Fish", "Shark", "Plunder Cranny",
    "Kelp Forest", "Fractalfly", "Evertree", "Butterflies", "Fruitflies",
    "Bumble Bee", "Fire Forge", "Cinder Forge", "Litter Nest", "Fractal Nest",
    "Equinox Nest", "Plat", "RIP Tide", "Verminous", "Demon Hound",
}


def pull(tables: str, fields: str, **kw: str) -> list[dict[str, str]]:
    rows, at = [], 0
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": tables,
            "fields": fields, "limit": "500", "offset": str(at), **kw,
        }).get("cargoquery", [])
        if not got:
            break
        rows += [one["title"] for one in got]
        at += len(got)
    return rows


names = {one["InternalName"]: html.unescape(one["Name"])
         for one in pull("ItemData", "InternalName,Name")}
drops = pull("ItemSourceData", "Item,SourceName,Chance,Quantity",
             where='Kind="Drop"')

by_source: dict[str, list[dict[str, str]]] = collections.defaultdict(list)
for one in drops:
    got = html.unescape((one["SourceName"] or "").strip())
    if got in WANTED:
        by_source[got].append(one)

for source in sorted(by_source):
    rows = by_source[source]
    print(f"===== {source}  ({len(rows)} rows) =====")
    shown = 0
    for one in rows:
        title = names.get(one["Item"])
        if not title:
            continue
        try:
            text = WIKI.read(title)
        except WikiError:
            text = None
        if not text:
            continue
        calls = re.findall(r"\{\{detdrops\|(.*?)\}\}", text, re.I)
        chance = one["Chance"]
        for call in calls:
            parts = [p.strip() for p in call.split("|")]
            if len(parts) >= 3 and parts[1] == chance:
                print(f"    {title}: {parts[0]}")
                shown += 1
                break
        if shown >= 3:
            break
    if shown == 0:
        print("    (no matching row found on any page)")
