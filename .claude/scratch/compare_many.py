"""How often the generated infobox matches the hand-written one, across a sample.

Read-only, nothing saved: the module is supplied through TemplateSandbox. Only
the infobox is compared -- the trailing source and used-in tables belong to a
later stage.
"""

from __future__ import annotations

import collections
import pathlib
import random
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LUA = pathlib.Path("wiki/Module_ItemBox.lua").read_text(encoding="utf-8")
HOW_MANY = 60


def infobox(html: str) -> list[str]:
    found = re.search(r"<aside[^>]*portable-infobox.*?</aside>", html, re.S)
    if not found:
        return []
    text = re.sub(r"<[^>]+>", "\n", found.group(0))
    return [one.strip() for one in text.splitlines() if one.strip()]


# every item that has a page drawing {{InfoItem}}, by internal name
pairs: list[tuple[str, str]] = []
at = 0
while True:
    got = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "ItemData",
        "fields": "InternalName,Name", "limit": "500", "offset": str(at),
    }).get("cargoquery", [])
    if not got:
        break
    pairs += [(one["title"]["Name"], one["title"]["InternalName"]) for one in got]
    at += len(got)

theirs_pages = set()
cont = None
while True:
    asked = {"action": "query", "format": "json", "titles": "Template:InfoItem",
             "prop": "transcludedin", "tilimit": "500", "tinamespace": "0"}
    if cont:
        asked["ticontinue"] = cont
    answer = WIKI._call(asked)
    for page in answer["query"]["pages"].values():
        theirs_pages |= {one["title"] for one in page.get("transcludedin", [])}
    cont = answer.get("continue", {}).get("ticontinue")
    if not cont:
        break

# A name two items share cannot be compared this way: the page is about one of
# them and nothing here says which, so rendering the other and calling the
# difference a fault would be measuring the sampler. A real page passes the
# internal name, which is what the 63 ambiguous ones are for.
shared = collections.Counter(name for name, _ in pairs)
usable = [
    (name, key) for name, key in pairs
    if name in theirs_pages and shared[name] == 1
]
print(f"{len(usable):,} items have a page drawing {{{{InfoItem}}}}; sampling {HOW_MANY}")
random.seed(11)
sample = random.sample(usable, HOW_MANY)

verdict: collections.Counter[str] = collections.Counter()
detail: list[tuple[str, list[str]]] = []
for name, key in sample:
    live = infobox(WIKI._call({
        "action": "parse", "format": "json", "page": name, "prop": "text",
    })["parse"]["text"]["*"])
    mine = infobox(WIKI._call({
        "action": "parse", "format": "json", "title": name,
        "text": "{{#invoke:ItemBox|render|%s}}" % key,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:ItemBox",
        "templatesandboxtext": LUA,
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)["parse"]["text"]["*"])
    if not live:
        verdict["no infobox on the live page"] += 1
        continue
    if live == mine:
        verdict["identical"] += 1
        continue
    added = [one for one in mine if one not in live]
    gone = [one for one in live if one not in mine]
    if added and not gone and "Set Info" in added:
        verdict["identical but for Set Info the wiki never filled in"] += 1
        continue
    verdict["differs"] += 1
    detail.append((name, [f"  live only: {gone}", f"  ours only: {added}"]))

print()
for what, count in verdict.most_common():
    print(f"  {count:3}  {what}")
print()
for name, lines in detail:
    print(f"--- {name}")
    for one in lines:
        print(one)
