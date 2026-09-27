"""Where the item migration stands, counted rather than remembered."""

from __future__ import annotations

import collections
import json
import pathlib
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.item_page import build  # noqa: E402

pages = json.loads(pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8"))

tally: collections.Counter[str] = collections.Counter()
notes_kept = residue_kept = 0
datarows_before = datarows_after = 0
for title, text in pages.items():
    _built = build(text)
    new, note = _built.text, _built.note
    tally[note] += 1
    if new is None:
        continue
    if "notes carried" in note:
        notes_kept += 1
    if "residue carried" in note:
        residue_kept += 1
    datarows_before += text.count("{{Sources/datarow")
    datarows_after += new.count("{{Sources/datarow")

print(f"{len(pages)} item pages on the wiki\n")
for note, count in tally.most_common():
    print(f"  {count:>5}  {note}")
print()
print(f"  {notes_kept:>5}  pages whose notes= is carried over")
print(f"  {residue_kept:>5}  pages with hand-written residue appended")
print(f"  {datarows_after}/{datarows_before} {{{{Sources/datarow}}}} calls preserved")
