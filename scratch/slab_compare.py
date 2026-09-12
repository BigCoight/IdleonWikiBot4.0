"""Our Slab numbering against the wiki's SlabOrder table. Read-only.

The wiki's table lists some items twice, so an item is taken at its first
number and the repeats are counted separately.
"""

from __future__ import annotations

import collections
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def ask(tables: str, fields: str, where: str = "", order: str = ""):
    out, at = [], 0
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": tables,
            "fields": fields, "where": where, "order_by": order,
            "limit": "500", "offset": str(at),
        })
        rows = [one["title"] for one in got.get("cargoquery", [])]
        out += rows
        at += len(rows)
        if len(rows) < 500:
            return out


ours = {one["Name"]: int(one["SlabOrder"]) + 1
        for one in ask("ItemData", "Name,SlabOrder", "SlabOrder >= 0", "SlabOrder")}

rows = ask("SlabOrder", "Item,Number", order="Number")
seen: dict[str, int] = {}
repeats: dict[str, list[int]] = collections.defaultdict(list)
for one in rows:
    name, number = one["Item"], int(one["Number"])
    if name in seen:
        repeats[name].append(number)
    else:
        seen[name] = number

print(f"ours   {len(ours)} items, 1..{max(ours.values())}")
print(f"theirs {len(rows)} rows for {len(seen)} items, {min(seen.values())}..{max(seen.values())}")
print(f"       {len(repeats)} listed more than once: "
      f"{[(n, seen[n], v) for n, v in list(repeats.items())[:6]]}")

numbers = collections.Counter(int(one["Number"]) for one in rows)
shared = [n for n, c in numbers.items() if c > 1]
gaps = [n for n in range(1, max(numbers) + 1) if n not in numbers]
print(f"       {len(shared)} numbers used twice, {len(gaps)} numbers unused")

both = sorted(set(ours) & set(seen))
same = [n for n in both if ours[n] == seen[n]]
print(f"\nin both: {len(both)}, of which {len(same)} carry the same number")
print(f"only ours: {len(set(ours) - set(seen))}")
print(f"only theirs: {sorted(set(seen) - set(ours))}")

drift = sorted(((ours[n], seen[n], n) for n in both if ours[n] != seen[n]))
print(f"\n{len(drift)} shared items numbered differently; the first ten:")
for a, b, name in drift[:10]:
    print(f"   {name:44} ours {a:>5}  theirs {b:>5}  ({a - b:+})")
