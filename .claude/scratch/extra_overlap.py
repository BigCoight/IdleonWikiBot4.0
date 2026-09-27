"""Where UsedinExtraData and ItemUses describe the same thing. Read-only."""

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


#: The wiki's Type wording, stripped of the tooltip markup some rows carry, to
#: the Kind we publish. Read off the rows themselves.
TO_KIND = {
    "post office": "PostOffice",
    "chip repository purchase": "Chip",
    "alchemy bubble": "Bubble",
    "alchemy vials": "Vial",
    "refining": "Refinery",
    "construction": "Building",
    "jewel spinner purchase": "Jewel",
}


def plain(text: str) -> str:
    text = html.unescape(html.unescape(text or ""))
    text = re.sub(r"<[^>]*>", "", text)
    return re.sub(r"\s+", " ", text).replace("\xa0", " ").strip().lower()


names = {one["InternalName"]: html.unescape(one["Name"] or "")
         for one in pull("ItemData", "InternalName,Name")}
by_name = {v: k for k, v in names.items()}

ours: dict[tuple[str, str], int] = collections.Counter()
for one in pull("ItemUses", "Item,Kind"):
    ours[(one["Item"], one["Kind"])] += 1

theirs: dict[tuple[str, str], int] = collections.Counter()
unmapped: collections.Counter[str] = collections.Counter()
for one in pull("UsedinExtraData", "Item,Type"):
    internal = by_name.get(html.unescape(one["Item"] or ""))
    if internal is None:
        unmapped["item not in ItemData"] += 1
        continue
    kind = TO_KIND.get(plain(one["Type"]).split("more info")[0].strip())
    if kind is None:
        unmapped[plain(one["Type"])[:46]] += 1
        continue
    theirs[(internal, kind)] += 1

both = set(ours) & set(theirs)
same = [k for k in both if ours[k] == theirs[k]]
print(f"our rows {sum(ours.values()):,} | their mappable rows {sum(theirs.values()):,}")
print(f"(item, kind) pairs in both: {len(both)}; same count on {len(same)}")
print(f"  pairs only they have : {len(set(theirs) - set(ours))}")
print(f"  pairs only we have   : {len(set(ours) - set(theirs))}")
print("\ntheir Types that map to no Kind of ours:")
for what, count in unmapped.most_common(12):
    print(f"    {count:4}  {what}")
