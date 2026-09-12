"""The published box against the notes it is given. Read-only, nothing saved."""

from __future__ import annotations

import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

MARKER = "NOTESRENDEREDHERE"
CALLS = [
    ("no notes", "{{ItemInfobox|EquipmentHats7}}"),
    ("plain notes", "{{ItemInfobox|EquipmentHats7|notes=" + MARKER + "}}"),
    ("a datarow in notes",
     "{{ItemInfobox|CopperBar|notes=" + MARKER +
     "{{Sources/datarow|source=Test Vein|blurb=a test}}}}"),
]

for label, text in CALLS:
    got = WIKI._call({
        "action": "parse", "format": "json", "title": "Copper Ore",
        "text": text, "prop": "text", "contentmodel": "wikitext",
    })
    html = got["parse"]["text"]["*"]
    box = re.search(r"<aside[^>]*portable-infobox", html)
    print(f"{label:22} box={'yes' if box else 'NO'}  "
          f"marker={'yes' if MARKER in html else 'no'}  "
          f"error={'YES' if 'error' in html.lower()[:4000] and 'Lua' in html else 'no'}")
    if MARKER in html:
        at = html.index(MARKER)
        print(f"{'':22} around: ...{re.sub(r'<[^>]+>', ' ', html[at - 90:at + 90])}...")
