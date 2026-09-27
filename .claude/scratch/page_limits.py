"""A whole rebuilt item page, rendered, against MediaWiki's own limits.

Each page now runs five module invocations and a good many Cargo queries, and
the box asks an expensive parser function. A page that exceeds a limit does not
fail loudly -- it silently truncates or prints a limit warning -- so the report
the parser returns is read rather than trusted. Read-only.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.item_page import build  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)
pages = json.loads(pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8"))

#: The worst cases to try: the heaviest of each shape rather than a random few.
WANTED = [
    "Copper Ore",          # 224-source item, the drop table's worst case
    "Silver Pen",          # drops from every monster in the game
    "Lucky Lad",
    "Prehistoric Bracers",  # the deepest recipe, six levels
    "Sword Stamp",         # a stamp, with its calculator
    "Power Statue",        # a statue
    "Golden Jam",          # a golden food
    "Cardboard Traps",     # a trap box
    "Oak Logs Card",       # a card
    "Fly",                 # used in a great many things
    "Bullfrog Horn",
    "Dementia Obol of Magisterial Metals",
]

LIMITS = {
    "expensivefunctioncount": "expensive parser calls",
    "postexpandincludesize": "post-expand include size",
    "templateargumentsize": "template argument size",
    "expansiondepth": "expansion depth",
    "ppvisitednodes": "preprocessor nodes",
}

print(f"{'page':38} {'exp':>7} {'post-expand':>18} {'nodes':>14}  notes")
trouble = 0
for title in WANTED:
    text = pages.get(title)
    if text is None:
        print(f"{title:38} not among the fetched pages")
        continue
    _built = build(text)
    new, _note = _built.text, _built.note
    if new is None:
        continue
    try:
        got = WIKI._call({"action": "parse", "format": "json", "title": title,
                          "text": new, "contentmodel": "wikitext",
                          "prop": "text|limitreportdata"}, post=True)["parse"]
    except WikiError as error:
        print(f"{title:38} FAILED: {error}")
        trouble += 1
        continue
    report = {one["name"].split("-")[-1]: one.get("0")
              for one in got.get("limitreportdata", [])}
    used = {one["name"].split("-")[-1]: (one.get("0"), one.get("1"))
            for one in got.get("limitreportdata", [])}
    html = got["text"]["*"]
    notes = []
    for key, said in LIMITS.items():
        pair = used.get(key)
        if not pair or pair[1] in (None, ""):
            continue
        try:
            at, most = float(pair[0]), float(pair[1])
        except (TypeError, ValueError):
            continue
        if most and at / most > 0.8:
            notes.append(f"{said} {at:.0f}/{most:.0f}")
    for bad in ("scribunto-error", "cargo-error", "Expensive parser function count",
                "node-count-exceeded", "expansion-depth-exceeded"):
        if bad in html:
            notes.append(f"HTML says {bad}")
    if notes:
        trouble += 1
    exp = used.get("expensivefunctioncount", ("?", "?"))
    post = used.get("postexpandincludesize", ("?", "?"))
    nodes = used.get("ppvisitednodes", ("?", "?"))
    print(f"{title:38} {exp[0]:>3}/{exp[1]:<3} {post[0]:>8}/{post[1]:<8} "
          f"{nodes[0]:>6}/{nodes[1]:<7}  {' '.join(notes) or 'ok'}")

print(f"\n{len(WANTED)} pages, {trouble} near or over a limit")
