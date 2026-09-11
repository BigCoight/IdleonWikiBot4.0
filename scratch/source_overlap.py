"""How much of ExtraSourceData we already publish, and how much is new.

Read-only. Matching is on the words of the label, because theirs is free text --
`Mining-Copper Vein` against our `Mining Copper` -- and neither is an id.
"""

from __future__ import annotations

import collections
import html
import re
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


def words(text: str) -> frozenset[str]:
    text = html.unescape(html.unescape(text or ""))
    text = re.sub(r"\[\[|\]\]", " ", text)
    text = re.sub(r"[^A-Za-z0-9 ]", " ", text)
    return frozenset(w.lower() for w in text.split() if len(w) > 2)


names = {one["InternalName"]: html.unescape(one["Name"] or "")
         for one in pull("ItemData", "InternalName,Name")}
by_name = {v: k for k, v in names.items()}

ours: dict[str, list[str]] = collections.defaultdict(list)
for one in pull("ItemSourceData", "Item,SourceName,Kind"):
    label = html.unescape((one["SourceName"] or "").strip())
    if label:
        ours[one["Item"]].append(label)

theirs = [one for one in pull("ExtraSourceData", "Item,Source,Link,SpecialText")
          if "{{{" not in (one["Item"] or "")]
print(f"{len(theirs):,} usable hand-written rows "
      f"(dropped {1230 - len(theirs)} with an unsubstituted parameter)")

verdict: collections.Counter[str] = collections.Counter()
examples: list[str] = []
for one in theirs:
    item = by_name.get(html.unescape(one["Item"] or ""))
    if item is None:
        verdict["item not in ItemData"] += 1
        continue
    mine = ours.get(item, [])
    if not mine:
        verdict["we have no source at all for this item"] += 1
        continue
    want = words(one["Source"]) | words(one["SpecialText"])
    hit = None
    for label in mine:
        got = words(label)
        if got and (got <= want or want <= got or len(got & want) >= 2):
            hit = label
            break
    if hit:
        verdict["we already have this source"] += 1
        if len(examples) < 6:
            examples.append(f"    ours {hit!r} ~ theirs {one['Source']!r}")
    else:
        verdict["theirs only"] += 1

print()
for what, count in verdict.most_common():
    print(f"  {what:38} {count}")
print("\nwhere they match:")
for one in examples:
    print(one)
