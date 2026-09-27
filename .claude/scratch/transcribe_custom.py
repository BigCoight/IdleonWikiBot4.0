"""Every {{Sources/datarow}} written on an item page, saved verbatim.

Those calls are what fill `ExtraSourceData`, and the rows vanish from the wiki
the moment the page stops making them. Stage 6 rewrites item pages, so the
seven that carry them have to carry them still.

Read-only; writes to scratch/custom_sources/.
"""

from __future__ import annotations

import collections
import html
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
OUT = pathlib.Path(".claude/scratch/custom_sources")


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


items = {html.unescape(one["Name"]) for one in pull("ItemData", "Name,SlabOrder")
         if one.get("SlabOrder") not in (None, "")}
stored = collections.Counter(one["_pageName" if "_pageName" in one else "P"]
                             for one in pull("ExtraSourceData", "_pageName=P"))
pages = sorted(p for p in stored if p in items)

OUT.mkdir(parents=True, exist_ok=True)
total = 0
index: list[str] = []
for title in pages:
    text = WIKI.read(title) or ""
    calls = re.findall(r"\{\{Sources/datarow.*?\}\}", text, re.S | re.I)
    total += len(calls)
    path = OUT / (title.replace("/", "_") + ".wiki")
    path.write_text("\n".join(calls) + "\n", encoding="utf-8")
    match = "ok" if len(calls) == stored[title] else "MISMATCH"
    index.append(f"{title:24} {len(calls):4} calls, {stored[title]:4} rows stored  {match}")
    print(f"  {index[-1]}")

print(f"\n{total} calls transcribed from {len(pages)} pages "
      f"({sum(stored[p] for p in pages)} rows in the table)")
(OUT / "_index.txt").write_text("\n".join(index) + "\n", encoding="utf-8")
