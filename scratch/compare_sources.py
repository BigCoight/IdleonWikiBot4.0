"""Render {{ItemSources}} from ItemSourceData and diff it against the live page.

Read-only, and nothing is saved: the new module is supplied to `action=parse`
through TemplateSandbox, so this asks "would it match" without publishing.

Only the drop table is compared, because it is the only part the live pages
draw the same way. The other sources are a second table the pages have never
had, and `{{detdrops}}` could not hold them: it has a Chance column and no
source but a drop has a chance.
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
LUA = pathlib.Path("wiki/Module_ItemSources.lua").read_text(encoding="utf-8")

WANTED = [
    ("Copper Ore", "Copper"),
    ("Goldfish", "Fish1"),
    ("Oak Logs", "OakTree"),
    ("Bob Joe Pickle", "BobJoePickle"),
    ("Red Headband", "EquipmentHats7"),
]


def table(html: str, caption: str) -> list[str]:
    """One table's own text, line by line, chosen by its caption."""
    for one in re.findall(r"<table.*?</table>", html, re.S):
        if caption.lower() in one.lower():
            text = re.sub(r"<[^>]+>", "\n", one)
            return [line.strip() for line in text.splitlines() if line.strip()]
    return []


def rendered(title: str, arg: str) -> str:
    answer = WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": "{{#invoke:ItemSources|render|%s}}" % arg,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:ItemSources",
        "templatesandboxtext": LUA,
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)
    return answer["parse"]["text"]["*"]


def live(title: str) -> str:
    try:
        answer = WIKI._call({
            "action": "parse", "format": "json", "page": title, "prop": "text",
        })
    except WikiError:
        return ""
    return answer["parse"]["text"]["*"]


for title, arg in WANTED:
    print(f"===== {title} =====")
    html = rendered(title, arg)
    if "error" in html.lower() and "Lua" in html:
        print(re.sub(r"<[^>]+>", " ", html)[:600])
        continue
    mine = table(html, "Detailed Drop Details")
    theirs = table(live(title), "Detailed Drop Details")
    if not mine and not theirs:
        print("  neither has a drop table")
    elif mine == theirs:
        print(f"  drop table identical ({len(mine)} lines)")
    else:
        for line in difflib.unified_diff(theirs, mine, "live", "ours", lineterm="", n=1):
            print("   ", line)
    extra = table(html, "Other Sources")
    if extra:
        print("  other sources table:", " | ".join(extra))
