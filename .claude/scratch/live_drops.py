"""The hand-written drop tables, as wikitext. Read-only."""

from __future__ import annotations

import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

for title in sys.argv[1:]:
    text = WIKI.read(title) or ""
    print(f"===== {title} =====")
    block = re.search(r"\{\{Detdrops/head.*?(?=\n==|\Z)", text, re.S)
    if block is None:
        print("  (no Detdrops block)")
        rows = re.findall(r"\{\{[Dd]rops?\|.*", text)
        for one in rows[:10]:
            print("  ", one)
        continue
    for line in block.group(0).splitlines():
        print("  ", line)
