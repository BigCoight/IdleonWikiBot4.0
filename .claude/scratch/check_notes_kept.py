"""Every non-empty notes= on an item page, against what the rebuild carries."""

from __future__ import annotations

import json
import pathlib
import sys

sys.path.insert(0, ".claude/scratch")
from idleonwikibot.core.wiki.item_page import build, first_call, parameter  # noqa: E402

pages = json.loads(pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8"))

had = lost = kept = 0
for title, text in pages.items():
    found = first_call(text)
    if found is None:
        continue
    notes = parameter(found[1], "notes").strip()
    if not notes:
        continue
    had += 1
    _built = build(text)
    new, _note = _built.text, _built.note
    if new is None or notes not in new:
        lost += 1
        print(f"LOST on {title}: {notes[:90]}")
    else:
        kept += 1

print(f"\n{had} pages carry a non-empty notes=; {kept} kept, {lost} lost")
