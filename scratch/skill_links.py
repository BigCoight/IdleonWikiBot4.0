"""Which link form the drop tables use, per skill. Read-only."""

from __future__ import annotations

import collections
import html
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.enemy.enemy_repo import EnemyRepo  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

WIKI = Wiki(DEFAULT_API)
SECTIONS = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
repo = Source.for_version(Version("1.21", sections_root=SECTIONS)).repo(EnemyRepo)

FIGHTING = {"FIGHTING", "error", "Paying_Respect"}
skill_of: dict[str, str] = {}
for key, one in repo.items():
    kind = (one.details.model_dump(by_alias=True).get("afkType") or "") if one.details else ""
    if kind and kind not in FIGHTING:
        skill_of[key] = kind
print(f"{len(skill_of)} skilling nodes: "
      f"{collections.Counter(skill_of.values()).most_common()}\n")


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
drops = pull("ItemSourceData", "Item,Reference,SourceName", where='Kind="Drop"')

seen: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
per_item: dict[str, set[str]] = collections.defaultdict(set)
for one in drops:
    per_item[one["Item"]].add(one["Reference"])

for one in drops:
    kind = skill_of.get(one["Reference"])
    if kind is None or len(per_item[one["Item"]]) != 1:
        continue
    title = names.get(one["Item"])
    if not title or sum(seen[kind].values()) >= 6:
        continue
    try:
        text = WIKI.read(title)
    except WikiError:
        continue
    if not text:
        continue
    for call in re.findall(r"\{\{detdrops\|(.*?)\|[\d.]+\|", text, re.I):
        seen[kind][call.strip()] += 1

for kind in sorted(seen):
    print(f"{kind}:")
    for form, count in seen[kind].most_common(6):
        print(f"    {count:3}  {form}")
for kind in sorted(set(skill_of.values())):
    if kind not in seen:
        print(f"{kind}: no sole-source item with a drop table")
