"""Render the recipe module and diff the drawn rows against the live page.

Read-only: the module goes to `action=parse` through TemplateSandbox. The data
rule is checked on all 410 elsewhere; this checks the Lua draws it.
"""

from __future__ import annotations

import difflib
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
LUA = pathlib.Path("wiki/Module_ItemRecipeTable.lua").read_text(encoding="utf-8")

#: Internal names only. The title is looked up, because pairing them by hand
#: is how `EquipmentHats3` gets called Iron Helmet when it is Thief Hood.
WANTED = ["TestObj1", "EquipmentRings27", "EquipmentShoes16",
          "EquipmentShoes41", "EquipmentHats3", "EquipmentHats18"]

_names = {}
for _one in WIKI._call({
    "action": "cargoquery", "format": "json", "tables": "ItemData",
    "fields": "InternalName,Name",
    "where": " OR ".join(f'InternalName="{one}"' for one in WANTED),
    "limit": "50"}).get("cargoquery", []):
    _names[_one["title"]["InternalName"]] = _one["title"]["Name"]


def tables(html: str) -> list[list[str]]:
    """The recipe tables' rows, flattened, with the padding kept.

    Only the tables inside the `detrecipe` block. A live item page also draws
    the anvil's own box and a used-in table, and taking tables by position
    pairs ours against one of those.
    """
    block = re.search(r'<div class="detrecipe".*?(?=<h[12]|\Z)', html, re.S)
    if block is None:
        return []
    out = []
    for one in re.findall(r"<table.*?</table>", block.group(0), re.S):
        rows = []
        for row in re.findall(r"<tr.*?</tr>", one, re.S):
            pad = re.search(r"padding-left:\s*([\d.]+)px", row)
            text = re.sub(r"<[^>]+>", " ", row)
            text = re.sub(r"\s+", " ", text).strip()
            if text:
                rows.append((f"[{pad.group(1)}] " if pad else "") + text)
        out.append(rows)
    return out


def rendered(title: str, arg: str) -> str:
    return WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": "{{#invoke:ItemRecipeTable|render|%s}}" % arg,
        "contentmodel": "wikitext", "prop": "text",
        "templatesandboxtitle": "Module:ItemRecipeTable",
        "templatesandboxtext": LUA,
        "templatesandboxcontentmodel": "Scribunto",
    }, post=True)["parse"]["text"]["*"]


for arg in WANTED:
    title = _names[arg]
    ours = tables(rendered(title, arg))
    theirs = tables(WIKI._call({
        "action": "parse", "format": "json", "page": title, "prop": "text",
    })["parse"]["text"]["*"])
    print(f"===== {title}  ({arg}) =====")
    if len(ours) != len(theirs):
        print(f"  table count differs: ours {len(ours)}, theirs {len(theirs)}")
    for at, (mine, live) in enumerate(zip(ours, theirs)):
        label = ("Recipe", "Totals")[at] if at < 2 else f"table {at}"
        if mine == live:
            print(f"  {label}: identical ({len(mine)} rows)")
        else:
            for line in difflib.unified_diff(live, mine, "live", "ours",
                                             lineterm="", n=0):
                print("     ", line)
