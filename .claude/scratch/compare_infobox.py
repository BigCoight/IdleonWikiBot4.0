"""Render an item's infobox from ItemData and diff it against the live page.

Read-only, and nothing is saved: the new module is supplied to `action=parse`
through TemplateSandbox, so this asks "would it match" without publishing
anything.

Only the infobox is compared. The live page also draws sources and used-in from
`{{InfoItem}}`'s trailing queries, and those are a later stage's problem.
"""

from __future__ import annotations

import difflib
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LUA = pathlib.Path(".claude/scratch/itembox.lua").read_text(encoding="utf-8")

#: A handful chosen to exercise different shapes: plain equipment, a resource
#: with a description, a set member, a weapon with a reach, a bag with a level.
WANTED = [
    ("Red Headband", "EquipmentHats7"),
    ("Copper Ore", "Copper"),
    ("Green Headband", "EquipmentHats6"),
    ("Wooden Spear", "TestObj1"),
    ("Bandit Bob's Bandana", ""),
]


def infobox(html: str) -> list[str]:
    """The infobox's own text, line by line, with markup and spacing dropped."""
    found = re.search(r'<aside[^>]*portable-infobox.*?</aside>', html, re.S)
    if not found:
        return []
    text = re.sub(r"<[^>]+>", "\n", found.group(0))
    return [one.strip() for one in text.splitlines() if one.strip()]


def rendered(title: str, arg: str) -> list[str]:
    answer = WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": "{{#invoke:ItemBox|render|%s}}" % arg,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:ItemBox",
        "templatesandboxtext": LUA,
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)
    return infobox(answer["parse"]["text"]["*"])


def live(title: str) -> list[str]:
    """The page's own infobox, or nothing where the wiki has no such page."""
    try:
        answer = WIKI._call({
            "action": "parse", "format": "json", "page": title, "prop": "text",
        })
    except WikiError:
        return []
    return infobox(answer["parse"]["text"]["*"])


for title, arg in WANTED:
    theirs, mine = live(title), rendered(title, arg)
    if not theirs:
        print(f"{title}: the live page draws no portable infobox -- skipped")
        continue
    if theirs == mine:
        print(f"{title}: IDENTICAL ({len(theirs)} lines)")
        continue
    print(f"{title}: DIFFERS")
    for line in difflib.unified_diff(theirs, mine, "live", "from ItemData", lineterm="", n=1):
        if line.startswith(("---", "+++", "@@")):
            continue
        print(f"    {line}")
