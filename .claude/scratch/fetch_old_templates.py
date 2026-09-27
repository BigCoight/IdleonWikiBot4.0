"""The templates the item modules still borrow, saved to read. Read-only."""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WANTED = [
    "Template:detdrops", "Template:detdrops/head",
    "Template:detrecipe", "Template:detrecipe/tab", "Template:detrecipe/totals",
    "Template:stampdata", "Template:Statuedata", "Template:gfoodbonus",
    "Template:Traps/row", "Template:Usedin/row",
]

wiki = Wiki(DEFAULT_API)
got = wiki.read_many(WANTED)
out = pathlib.Path(".claude/scratch/old_templates.json")
out.write_text(json.dumps(got, indent=1), encoding="utf-8")
for title in WANTED:
    text = got.get(title)
    print(f"{title:28} {'missing' if text is None else str(len(text)) + ' bytes'}")
print(f"\nsaved to {out}")
