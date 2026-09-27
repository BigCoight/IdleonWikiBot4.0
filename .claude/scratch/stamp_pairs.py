"""Pair our stamps with the wiki's by what they are upgraded with, not by name.

A name can differ without anything being wrong. The material and the order
number are facts about the stamp, so pairing on those says whether the two
rosters describe the same 128 things.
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


def plain(text: str) -> str:
    return re.sub(r"[^a-z]", "", H.unescape(str(text or "")).lower())


names = {one["InternalName"]: H.unescape(one["Name"])
         for one in pull("ItemData", "InternalName,Name")}
ours = pull("StampData", "Item,EffectText,UpgradeText,MaterialItem,ItemId")
theirs = pull("Stamps", "_pageName=P,Bonus,Material,OrderNumber,Type")

by_material: dict[str, list[dict[str, str]]] = collections.defaultdict(list)
for one in theirs:
    by_material[plain(one["Material"])].append(one)

verdict: collections.Counter[str] = collections.Counter()
name_only: list[str] = []
bonus_off: list[str] = []
for one in ours:
    mine_name = names.get(one["Item"], one["Item"])
    material = plain(names.get(one["MaterialItem"], one["MaterialItem"]))
    candidates = by_material.get(material, [])
    if not candidates:
        verdict["no wiki stamp uses this material"] += 1
        continue
    same_name = [c for c in candidates if plain(c["P"]) == plain(mine_name)]
    if same_name:
        verdict["paired, same name"] += 1
        continue
    if len(candidates) == 1:
        other = candidates[0]
        verdict["paired by material, different name"] += 1
        agree = plain(one["EffectText"]).endswith(plain(other["Bonus"]).lstrip())
        name_only.append(
            f"{one['Item']:10} ours {mine_name[:24]:26} wiki {other['P'][:26]:28}"
            f" bonus agrees: {agree}")
    else:
        verdict["several wiki stamps share the material"] += 1

print(f"our stamps {len(ours)}, wiki stamps {len(theirs)}\n")
for what, count in verdict.most_common():
    print(f"  {what:44} {count}")
print("\npaired by material but named differently:")
for one in name_only:
    print("   ", one)
