"""Render the module for the items the sandbox will show. Read-only."""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LUA = pathlib.Path("wiki/Module_ItemSources.lua").read_text(encoding="utf-8")

WANTED = [
    ("Copper Ore", "Copper"),
    ("Goldfish", "Fish1"),
    ("Bob Joe Pickle", "BobJoePickle"),
    ("Crystal Capped", "BadgeI1"),
    ("Newbie Card Pack", "CardPack1"),
    ("Red Headband", "EquipmentHats7"),
    ("Wooden Spear", "TestObj1"),
    ("A title that names nothing", "NoSuchItemAtAll"),
]

for title, arg in WANTED:
    answer = WIKI._call({
        "action": "parse", "format": "json", "title": "User:BigCoight/sandbox",
        "text": "{{#invoke:ItemSources|render|%s}}" % arg,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:ItemSources",
        "templatesandboxtext": LUA,
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)
    html = answer["parse"]["text"]["*"]
    text = re.sub(r"<[^>]+>", "\n", html)
    lines = [one.strip() for one in text.splitlines() if one.strip()]
    print(f"===== {title}  ({arg}) =====")
    print("   ", " | ".join(lines)[:500])
    reds = re.findall(r'title="([^"]+) \(page does not exist\)"', html)
    if reds:
        print("    RED LINKS:", ", ".join(sorted(set(reds))))
