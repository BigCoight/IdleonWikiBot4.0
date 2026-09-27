"""Render a spread of rebuilt item pages and look for anything broken.

Read-only: the text is rendered through the API, never saved. Every page that
carries notes or hand-written residue is included, since those are the ones with
something to lose.
"""

from __future__ import annotations

import collections
import html as H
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
from infobox import read  # noqa: E402

WIKI = Wiki(DEFAULT_API)
pages = json.loads(pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8"))


def ask(fields: str):
    out, at = [], 0
    while True:
        got = WIKI._call({"action": "cargoquery", "format": "json",
                          "tables": "ItemData", "fields": fields,
                          "limit": "500", "offset": str(at)})
        rows = [one["title"] for one in got.get("cargoquery", [])]
        out += rows
        at += len(rows)
        if len(rows) < 500:
            return out


by_name: dict[str, list[dict]] = collections.defaultdict(list)
for one in ask("Name,InternalName,SlabOrder"):
    by_name[H.unescape(one["Name"] or "")].append(one)


def argument_for(title: str) -> str:
    rivals = by_name.get(title, [])
    if len(rivals) <= 1:
        return ""
    slab = [one for one in rivals if one["SlabOrder"] is not None]
    if len(slab) == 1:
        return ""
    real = [one for one in rivals if "Replica" not in one["InternalName"]]
    return (real or rivals)[0]["InternalName"]


built = {}
for title, text in pages.items():
    _built = build(text, argument_for(title), has_item=title in by_name)
    new, note = _built.text, _built.note
    if new is not None:
        built[title] = (new, note)

#: Everything with something to lose, plus a random spread of the rest.
precious = [t for t, (_, note) in built.items() if "carried" in note]
random.seed(3)
rest = random.sample([t for t in built if t not in precious], 40)
sample = sorted(set(precious) | set(rest))

print(f"{len(built)} pages would be rebuilt; rendering {len(sample)} of them "
      f"({len(precious)} carry notes or residue)\n")

bad = 0
for title in sample:
    new, note = built[title]
    try:
        html = WIKI._call({"action": "parse", "format": "json", "title": title,
                           "text": new, "contentmodel": "wikitext",
                           "prop": "text"}, post=True)["parse"]["text"]["*"]
    except WikiError as error:
        print(f"  {title:34} FAILED: {error}")
        bad += 1
        continue
    trouble = []
    if "scribunto-error" in html or "cargo-error" in html:
        found = re.search(r'class="(?:scribunto-)?error"[^>]*>(.{0,140})', html, re.S)
        trouble.append("ERROR: " + re.sub(r"<[^>]+>", " ", found.group(1) if found else ""))
    if "portable-infobox" not in html:
        trouble.append("NO INFOBOX")
    if "BAD NUMBER" in html:
        trouble.append("BAD NUMBER")
    if "{{" in html or "}}" in html:
        trouble.append("UNEXPANDED TEMPLATE")
    if "Expensive parser function count exceeded" in html:
        trouble.append("EXPENSIVE LIMIT")
    if trouble:
        bad += 1
        print(f"  {title:34} {' | '.join(trouble)[:160]}")

print(f"\n{len(sample)} pages rendered, {bad} with a problem")
