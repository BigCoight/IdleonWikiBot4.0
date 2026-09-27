"""The wiki's own words for a source, read off items that have only that one."""

from __future__ import annotations

import collections
import html
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)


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
drops = pull("ItemSourceData", "Item,SourceName", where='Kind="Drop"')

per_item: dict[str, set[str]] = collections.defaultdict(set)
for one in drops:
    per_item[one["Item"]].add(html.unescape((one["SourceName"] or "").strip()))

WANTED = ["Small Fish", "Medium Fish", "Large Fish", "Shark", "Plunder Cranny",
          "Kelp Forest", "Fractalfly", "Evertree", "Butterflies", "Fruitflies",
          "Bumble Bee", "Fire Forge", "Cinder Forge", "Plat", "Verminous",
          "Litter Nest", "Fractal Nest", "Equinox Nest"]

for source in WANTED:
    sole = [item for item, got in per_item.items() if got == {source}]
    print(f"===== {source} ({len(sole)} items have only this source)")
    shown = 0
    for item in sole:
        title = names.get(item)
        if not title:
            continue
        try:
            text = WIKI.read(title)
        except WikiError:
            text = None
        if not text:
            continue
        calls = re.findall(r"\{\{detdrops\|(.*?)\}\}", text, re.I)
        got = sorted({c.split("|")[0].strip() for c in calls})
        if got:
            print(f"    {title}: {got}")
            shown += 1
        if shown >= 2:
            break
    if shown == 0:
        print("    (no page carries a drop table for it)")
