"""A rebuilt item page rendered whole: does every block it claims actually draw?

Read-only. Checks what the page ought to show against what the game's tables say
it has, so a block that silently drew nothing is caught rather than assumed.
"""

from __future__ import annotations

import json
import pathlib
import random
import re
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.item_page import build  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)
pages = json.loads(pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8"))


def one_of(table: str, where: str) -> bool:
    got = WIKI._call({"action": "cargoquery", "format": "json", "tables": table,
                      "fields": "COUNT(*)=N", "where": where, "limit": "1"})
    rows = got.get("cargoquery", [])
    return bool(rows) and int(rows[0]["title"]["N"]) > 0


def internal_of(title: str) -> str | None:
    got = WIKI._call({"action": "cargoquery", "format": "json", "tables": "ItemData",
                      "fields": "InternalName,SlabOrder",
                      "where": f'Name="{title}" AND SlabOrder IS NOT NULL',
                      "limit": "1"})
    rows = got.get("cargoquery", [])
    return rows[0]["title"]["InternalName"] if rows else None


random.seed(11)
sample = random.sample(sorted(pages), 45)

bad = 0
for title in sample:
    text = pages[title]
    _built = build(text)
    new, _note = _built.text, _built.note
    if new is None:
        continue
    internal = internal_of(title)
    if internal is None:
        print(f"{title:36} no Slab item of that name -- page needs the argument")
        continue
    try:
        html = WIKI._call({"action": "parse", "format": "json", "title": title,
                           "text": new, "contentmodel": "wikitext",
                           "prop": "text"}, post=True)["parse"]["text"]["*"]
    except WikiError as error:
        print(f"{title:36} FAILED: {error}")
        bad += 1
        continue

    want = {
        "infobox": (True, "portable-infobox" in html),
        "sources": (one_of("ItemSourceData", f'Item="{internal}"'),
                    "ItemSources" in html or "Other Sources" in html),
        "recipe": (one_of("ItemRecipes", f'Item="{internal}"'), "detrecipe" in html),
        "used in": (one_of("ItemUses", f'Item="{internal}"'), "is used in" in html),
        "stamp": (one_of("StampData", f'Item="{internal}"'), "stampDiv" in html),
        "traps": (one_of("TrapBoxTiers", f'Item="{internal}"'), "Trap_Efficiency" in html),
    }
    missing = [k for k, (expected, drawn) in want.items() if expected and not drawn]
    spare = [k for k, (expected, drawn) in want.items()
             if not expected and drawn and k not in ("sources",)]
    errors = "scribunto-error" in html or "cargo-error" in html
    if missing or spare or errors:
        bad += 1
        note = []
        if missing:
            note.append(f"MISSING {missing}")
        if spare:
            note.append(f"UNEXPECTED {spare}")
        if errors:
            note.append("ERROR IN PAGE")
        print(f"{title:36} {' '.join(note)}")

print(f"\n{len(sample)} pages rendered whole, {bad} with a problem")
