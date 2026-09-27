"""Which Slab items have no article, and which of those should get one.

Being in the Slab is what earns an item a page, but two families are in it and
want none: a replica trophy or nametag above index 0 is the same cosmetic bought
again, and index 0 is the shop item that cycles them. Read-only.
"""

from __future__ import annotations

import collections
import html as H
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

#: Names that are one cosmetic bought over and over. Only the first gets a page.
REPLICA = re.compile(r"^(TrophyReplica|EquipmentNametagReplica)(\d+)$")


def ask(fields: str):
    out, at = [], 0
    while True:
        got = WIKI._call({"action": "cargoquery", "format": "json",
                          "tables": "ItemData", "fields": fields,
                          "limit": "500", "offset": str(at)})
        rows = [one["title"] for one in got.get("cargoquery", [])]
        out += rows
        at += len(rows)
        if len(rows) < 500:
            return out


items = ask("Name,InternalName,SlabOrder,Type")
by_name: dict[str, list[dict]] = collections.defaultdict(list)
for one in items:
    by_name[H.unescape(one["Name"] or "")].append(one)

in_slab = {name for name, rivals in by_name.items()
           if any(one["SlabOrder"] is not None for one in rivals)}

titles = set()
keep = ""
while True:
    ask_for = {"action": "query", "format": "json", "list": "allpages",
               "apnamespace": "0", "aplimit": "500"}
    if keep:
        ask_for["apcontinue"] = keep
    got = WIKI._call(ask_for)
    titles |= {one["title"] for one in got["query"]["allpages"]}
    keep = got.get("continue", {}).get("apcontinue", "")
    if not keep:
        break
print(f"{len(titles)} articles on the wiki; {len(in_slab)} item names in the Slab")

missing = sorted(one for one in in_slab if one and one not in titles)
print(f"{len(missing)} Slab item names have no article\n")

wanted, skipped = [], []
for name in missing:
    rivals = by_name[name]
    replicas = [REPLICA.match(one["InternalName"]) for one in rivals]
    # A name carried only by replicas above index 0 is the same cosmetic again.
    if replicas and all(m and m.group(2) != "0" for m in replicas):
        skipped.append((name, [one["InternalName"] for one in rivals]))
        continue
    wanted.append(name)

print(f"{len(skipped)} skipped as a repeat replica, e.g.:")
for name, which in skipped[:5]:
    print(f"   {name:34} {which}")
print(f"\n{len(wanted)} to create. First 20:")
for name in wanted[:20]:
    print(f"   {name}")

kinds = collections.Counter(
    by_name[name][0]["Type"] or "(none)" for name in wanted)
print("\nby type:")
for kind, n in kinds.most_common(12):
    print(f"   {n:>4}  {kind}")

import pathlib
pathlib.Path(".claude/scratch/to_create.txt").write_text(
    "\n".join(wanted) + "\n", encoding="utf-8")
print(f"\nwritten to scratch/to_create.txt")
