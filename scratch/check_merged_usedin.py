"""Our merged used-in table against the live {{Usedin}}. Read-only."""

from __future__ import annotations

import difflib
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LUA = pathlib.Path("wiki/Module_ItemUsedIn.lua").read_text(encoding="utf-8")
WANTED = ["Bug1", "Copper", "Grasslands3", "IronBar", "Fish1", "Refinery1"]

names = {}
for one in WIKI._call({
    "action": "cargoquery", "format": "json", "tables": "ItemData",
    "fields": "InternalName,Name",
    "where": " OR ".join(f'InternalName="{k}"' for k in WANTED),
    "limit": "20"}).get("cargoquery", []):
    names[one["title"]["InternalName"]] = one["title"]["Name"]


def rows_of(html: str) -> list[str]:
    block = re.search(r"<table[^>]*>.*?</table>", html, re.S)
    if block is None:
        return []
    out = []
    for row in re.findall(r"<tr.*?</tr>", block.group(0), re.S):
        icon = "img" if "<img" in row else "   "
        text = re.sub(r"<[^>]+>", " | ", row)
        text = re.sub(r"\s+", " ", text).strip(" |").strip()
        if text:
            out.append(f"[{icon}] {text}")
    return out


for internal in WANTED:
    title = names.get(internal, internal)
    ours = WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": "{{#invoke:ItemUsedIn|render|%s}}" % internal,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:ItemUsedIn",
        "templatesandboxtext": LUA,
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)["parse"]["text"]["*"]
    theirs = WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": "{{Usedin|%s}}" % title,
        "contentmodel": "wikitext", "prop": "text",
    }, post=True)["parse"]["text"]["*"]
    mine, live = rows_of(ours), rows_of(theirs)
    icons = sum(1 for r in mine if r.startswith("[img]"))
    print(f"===== {title} =====  ours {len(mine)} rows ({icons} with an icon), "
          f"live {len(live)}")
    if "scribunto" in ours.lower():
        print("   ", re.sub(r"<[^>]+>", " ", ours)[:300]); continue
    for line in difflib.unified_diff(live, mine, "live", "ours", lineterm="", n=0):
        if not line.startswith(("---", "+++", "@@")):
            print("   ", line[:150])
