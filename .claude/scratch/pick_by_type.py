"""Two items of every `Type`, preferring ones with something to show.

Read-only. Writes the picks to scratch/type_picks.json.
"""

from __future__ import annotations

import collections
import html
import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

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


items = pull("ItemData", "InternalName,Name,Type,SlabOrder")
for one in items:
    one["Name"] = html.unescape(one["Name"] or "")
sources = collections.Counter(one["Item"] for one in pull("ItemSourceData", "Item"))
uses = collections.Counter(one["Item"] for one in pull("ItemUses", "Item"))
recipes = {one["Recipe"] for one in pull("ItemRecipeSteps", "Recipe")}

by_type: dict[str, list[dict[str, str]]] = collections.defaultdict(list)
for one in items:
    by_type[one["Type"] or "(blank)"].append(one)


def richness(one: dict[str, str]) -> int:
    k = one["InternalName"]
    return sources[k] * 2 + uses[k] + (6 if k in recipes else 0)


#: Up to four per type go forward, so a pick whose page turns out to be missing
#: can be replaced without another round of queries.
short: dict[str, list[dict[str, str]]] = {}
for kind, got in by_type.items():
    got = [one for one in got if one["Name"]]
    got.sort(key=lambda one: (one.get("SlabOrder") not in (None, ""), richness(one)),
             reverse=True)
    short[kind] = got[:4]

titles = sorted({one["Name"] for got in short.values() for one in got})
print(f"{len(by_type)} types, {len(titles)} candidate titles to check")

live: dict[str, str | None] = {}
for start in range(0, len(titles), 50):
    live.update(WIKI.read_many(titles[start : start + 50]))

picked: dict[str, list[dict[str, str]]] = {}
for kind, got in short.items():
    ranked = sorted(got, key=lambda one: (live.get(one["Name"]) is not None,
                                          one.get("SlabOrder") not in (None, ""),
                                          richness(one)), reverse=True)
    picked[kind] = [{"internal": one["InternalName"], "name": one["Name"],
                     "type": kind,
                     "live": live.get(one["Name"]) is not None,
                     "slab": one.get("SlabOrder") not in (None, "")}
                    for one in ranked[:2]]

total = sum(len(v) for v in picked.values())
with_page = sum(1 for v in picked.values() for one in v if one["live"])
print(f"{total} pages to draft; {with_page} have an article to compare against")
short_types = [k for k, v in picked.items() if len(v) < 2]
print(f"types yielding fewer than two: {len(short_types)} {short_types}")
pathlib.Path(".claude/scratch/type_picks.json").write_text(
    json.dumps(picked, ensure_ascii=False, indent=1), encoding="utf-8")
