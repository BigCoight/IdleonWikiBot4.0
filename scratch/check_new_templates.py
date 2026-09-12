"""The four item blocks rendered through our own templates. Read-only.

One item of each kind the blocks cover, checked for the markup each has to
produce: the calculators' hooks, the recipe's two tabs, the drop table's
columns.
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

#: item, what it is, and what its render has to contain.
CASES = [
    ("Acorn Topper", "craftable", "{{ItemRecipe}}",
     ["detrecipe", "tabber", "Totals", "padding-left"]),
    ("Copper Ore", "has drops", "{{ItemSources}}",
     ["wikitable sortable", "Chance", "Quantity"]),
    ("Sword Stamp", "a stamp", "{{ItemSections}}",
     ["stampDiv", "bonusDiv", "valInput", "resultB", "resultC", "data-func",
      "data-offset"]),
    ("Power Statue", "a statue", "{{ItemSections}}",
     ["statueDiv", "bonusDiv", "result1", "result2", "data-amount"]),
    ("Golden Jam", "a golden food", "{{ItemSections}}",
     ["gfoodDiv", "bonusDiv", "data-amount"]),
    ("Cardboard Traps", "a trap box", "{{ItemSections}}",
     ["Trap_Efficiency", "Qty Eff", "Shiny Eff", "x/h", "data-sort-value"]),
]

bad = 0
for title, what, call, wanted in CASES:
    got = WIKI._call({
        "action": "parse", "format": "json", "title": title,
        "text": call, "prop": "text", "contentmodel": "wikitext",
    })
    html = got["parse"]["text"]["*"]
    errors = re.findall(r'class="(?:scribunto-error|error)"', html)
    missing = [one for one in wanted if one not in html]
    old = [one for one in ("detdrops", "stampdata", "Statuedata", "gfoodbonus")
           if one in html]
    note = []
    if errors:
        note.append(f"{len(errors)} LUA ERROR")
    if missing:
        note.append(f"MISSING {missing}")
    if old:
        note.append(f"OLD TEMPLATE {old}")
    if note:
        bad += 1
    print(f"{title:18} {what:14} {' '.join(note) or 'ok'}")
    if errors:
        at = re.search(r'class="(?:scribunto-error|error)"', html)
        print("   ", re.sub(r"<[^>]+>", " ", html[at.start():at.start() + 260]))

print(f"\n{len(CASES)} cases, {bad} with a problem")
