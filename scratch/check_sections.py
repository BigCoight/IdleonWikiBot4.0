"""Our kind-specific sections against the live pages. Read-only."""

from __future__ import annotations

import difflib
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LUA = pathlib.Path("wiki/Module_ItemSections.lua").read_text(encoding="utf-8")

WANTED = ["Sword Stamp", "Power Statue", "Thicc Skin Statue", "Butter Bar",
          "Cardboard Traps", "Copper Ore"]


def flat(html: str) -> list[str]:
    text = re.sub(r"<[^>]+>", "\n", html)
    return [one.strip() for one in text.splitlines() if one.strip()]


for title in WANTED:
    got = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "ItemData",
        "fields": "InternalName", "where": f'Name="{title}"', "limit": "1",
    }).get("cargoquery", [])
    if not got:
        print(f"===== {title} ===== no ItemData row")
        continue
    internal = got[0]["title"]["InternalName"]
    ours = WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": "{{#invoke:ItemSections|render|%s}}" % internal,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:ItemSections",
        "templatesandboxtext": LUA,
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)["parse"]["text"]["*"]
    live = WIKI._call({
        "action": "parse", "format": "json", "page": title, "prop": "text",
    })["parse"]["text"]["*"]
    print(f"===== {title} ({internal}) =====")
    if "error" in ours.lower() and "script" in ours.lower():
        print("  SCRIPT ERROR:", re.sub(r"<[^>]+>", " ", ours)[:300])
        continue
    mine = flat(ours)
    if not mine:
        print("  draws nothing")
        continue
    # The live page has the same block among its others; find ours inside it.
    marker = mine[0]
    if marker in flat(live):
        window = flat(live)
        start = window.index(marker)
        theirs = window[start : start + len(mine)]
        if theirs == mine:
            print(f"  identical ({len(mine)} lines)")
        else:
            for line in difflib.unified_diff(theirs, mine, "live", "ours",
                                             lineterm="", n=0):
                if not line.startswith(("---", "+++", "@@")):
                    print("   ", line[:150])
    else:
        print(f"  ours starts {marker!r}, not found on the live page")
        print("   ours:", " | ".join(mine)[:300])
