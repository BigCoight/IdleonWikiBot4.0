"""Pages that have just been migrated, rendered as a reader sees them.

Read-only. A page that saved is not a page that works: the blocks have to draw,
the written sources have to be in the table, and nothing may carry a Lua error.
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from infobox import read  # noqa: E402

WIKI = Wiki(DEFAULT_API)

WANTED = sys.argv[1:] or [
    "1 HR Time Candy", "2021 Giftmas Box", "Acorn Topper", "Abyssal Robe",
    "8 Ball Chain", "Aegean Coral",
]

print(f"{'page':32} {'box':>5} {'rows':>5} {'stored':>7}  notes")
bad = 0
for title in WANTED:
    html = WIKI._call({"action": "parse", "format": "json", "page": title,
                       "prop": "text"})["parse"]["text"]["*"]
    _got, rows = read(html)
    stored = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "WrittenSourceData",
        "fields": "COUNT(*)=N", "where": f'_pageName="{title}"', "limit": "1",
    })["cargoquery"][0]["title"]["N"]
    trouble = []
    if "Lua error" in html or "scribunto-error" in html:
        found = re.search(r"Lua error[^<]{0,90}", html)
        trouble.append(found.group(0) if found else "LUA ERROR")
    if "portable-infobox" not in html:
        trouble.append("NO INFOBOX")
    if "{{" in html:
        trouble.append("UNEXPANDED TEMPLATE")
    if trouble:
        bad += 1
    print(f"{title:32} {'yes' if 'portable-infobox' in html else 'NO':>5} "
          f"{len(rows):>5} {stored:>7}  {' '.join(trouble) or 'ok'}")

total = WIKI._call({"action": "cargoquery", "format": "json",
                    "tables": "WrittenSourceData", "fields": "COUNT(*)=N",
                    "limit": "1"})["cargoquery"][0]["title"]["N"]
print(f"\nWrittenSourceData now holds {total} row(s); {bad} page(s) with a problem")
