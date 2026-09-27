"""What the rollout would do to every item page, counted. Read-only.

Nothing is written. This is the plan: which pages are rebuilt, which are left
alone and why, which need their item named, and what is preserved.
"""

from __future__ import annotations

import collections
import html as H
import json
import pathlib
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.item_page import build  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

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


items = ask("Name,InternalName,SlabOrder")
by_name: dict[str, list[dict]] = collections.defaultdict(list)
for one in items:
    by_name[H.unescape(one["Name"] or "")].append(one)

#: A page must name its item where the title is shared and the Slab settles
#: nothing. A replica is the shop item bought to cycle cosmetics, so where one
#: shares a title with the thing it replicates, the page is about the thing.
def argument_for(title: str) -> str:
    rivals = by_name.get(title, [])
    if len(rivals) <= 1:
        return ""
    slab = [one for one in rivals if one["SlabOrder"] is not None]
    if len(slab) == 1:
        return ""
    real = [one for one in rivals if "Replica" not in one["InternalName"]]
    return (real or rivals)[0]["InternalName"]


tally: collections.Counter[str] = collections.Counter()
named, notes, residue, datarows_in, datarows_out = [], 0, 0, 0, 0
for title, text in sorted(pages.items()):
    arg = argument_for(title)
    _built = build(text, arg, has_item=title in by_name)
    new, note = _built.text, _built.note
    tally[note] += 1
    if new is None:
        continue
    if arg:
        named.append((title, arg))
    notes += "notes carried" in note
    residue += "residue carried" in note
    datarows_in += text.count("{{Sources/datarow")
    datarows_out += new.count("{{Sources/datarow")

print(f"{len(pages)} item pages on the wiki\n")
rebuilt = sum(n for note, n in tally.items() if not note.startswith(("a redirect", "no item")))
print(f"  {rebuilt:>5}  rebuilt")
for note, n in tally.most_common():
    if note.startswith(("a redirect", "no item")):
        print(f"  {n:>5}  LEFT ALONE: {note}")
print()
for note, n in tally.most_common():
    if not note.startswith(("a redirect", "no item")):
        print(f"       {n:>5}  {note}")
print(f"\n  {notes} pages carry notes across, {residue} carry hand-written residue")
print(f"  {datarows_out}/{datarows_in} {{{{Sources/datarow}}}} calls preserved")
print(f"\n  {len(named)} pages must name their item:")
for title, arg in named:
    print(f"       {title:34} {arg}")

#: Items worth a page: in the Slab, named, and not a replica above index 0.
def wants_a_page(name: str) -> bool:
    if not name or name in pages:
        return False
    return any(one["SlabOrder"] is not None for one in by_name[name])


missing = sorted(one for one in by_name if wants_a_page(one))
print(f"\n  {len(missing)} Slab items have no page at all; a rollout would create them")
for name in missing[:12]:
    print(f"       {name}")
if len(missing) > 12:
    print(f"       ... and {len(missing) - 12} more")
