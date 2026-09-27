"""How each stamp finds its description line, and whether it finds the right one.

Read-only. Compares the line `place_of` picks against the bonus the wiki's own
stamp page states, which editors typed from the game.
"""

from __future__ import annotations

import html as H
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.item.specific_item_repo import SpecificItemRepo  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

WIKI = Wiki(DEFAULT_API)
SECTIONS = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
version = Version("1.21", sections_root=SECTIONS)
groups = json.loads((SECTIONS / "1.21" / "StampDescriptions.json").read_text(encoding="utf-8"))
repo = Source.for_version(version).repo(SpecificItemRepo)

def tidy(text: str) -> str:
    return re.sub(r"\s+", " ", str(text).replace("_", " ")).strip()

#: What the wiki says each stamp gives, from its own page.
wiki = {}
for one in WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "Stamps",
        "fields": "_pageName=P,Bonus,Material,OrderNumber", "limit": "500",
    }).get("cargoquery", []):
    wiki[H.unescape(one["title"]["P"])] = one["title"]

names = {}
for one in WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "ItemData",
        "fields": "InternalName,Name", "where": 'TypeGen="aStamp"', "limit": "500",
    }).get("cargoquery", []):
    names[one["title"]["InternalName"]] = H.unescape(one["title"]["Name"])

BOOK = {"StampA": 0, "StampB": 1, "StampC": 2}
rows = []
for key, item in repo.items():
    stamp = getattr(item, "stamp_data", None)
    if stamp is None:
        continue
    letters = re.match(r"(Stamp[ABC])(\d+)", key)
    if not letters:
        continue
    book, number = letters.group(1), int(letters.group(2))
    group = groups[BOOK[book]]
    ours = tidy(getattr(item, "bonus", "") or "")
    name = names.get(key, key)
    said = wiki.get(name, {})
    rows.append({
        "key": key, "name": name, "book": book, "number": number,
        "ours": ours,
        "by_number": tidy(group[number]) if number < len(group) else "",
        "by_number_1": tidy(group[number - 1]) if 0 <= number - 1 < len(group) else "",
        "wiki": tidy(said.get("Bonus") or ""),
    })

print(f"{len(rows)} stamps\n")
def close(a: str, b: str) -> bool:
    strip = lambda s: re.sub(r"[^a-z]", "", s.lower())
    return bool(a) and bool(b) and strip(a).endswith(strip(b).lstrip("%"))

hit_ours = sum(1 for r in rows if close(r["ours"], r["wiki"]))
hit_n = sum(1 for r in rows if close(r["by_number"], r["wiki"]))
hit_n1 = sum(1 for r in rows if close(r["by_number_1"], r["wiki"]))
print(f"lines matching the wiki's stated bonus:")
print(f"   what the repo picked : {hit_ours}/{len(rows)}")
print(f"   group[number]        : {hit_n}/{len(rows)}")
print(f"   group[number - 1]    : {hit_n1}/{len(rows)}")
print("\nwhere the repo's pick disagrees with the wiki:")
shown = 0
for r in rows:
    if not close(r["ours"], r["wiki"]) and r["wiki"]:
        shown += 1
        if shown <= 10:
            print(f"   {r['key']:10} {r['name'][:24]:26} ours {r['ours'][:34]!r}")
            print(f"   {'':10} {'':26} wiki {r['wiki'][:34]!r}")
            print(f"   {'':10} {'':26} [n] {r['by_number'][:34]!r}")
print(f"   ... {shown} disagree in total")
