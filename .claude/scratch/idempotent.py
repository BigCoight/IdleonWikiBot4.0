"""Building a page twice, to see whether the second run changes it again.

A bulk rollout gets re-run: interrupted halfway, or repeated after a fix. If the
second pass does not produce the same text as the first, a page picks up a
second copy of something each time it runs.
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


unstable, grew, checked = [], [], 0
for title, text in sorted(pages.items()):
    arg = argument_for(title)
    _built = build(text, arg, has_item=title in by_name)
    once, _ = _built.text, _built.note
    if once is None:
        continue
    checked += 1
    _built = build(once, arg, has_item=True)
    twice, _ = _built.text, _built.note
    if twice != once:
        unstable.append(title)
        if twice is not None and len(twice) > len(once):
            grew.append((title, len(once), len(twice)))

print(f"{checked} pages built twice")
print(f"  {len(unstable)} differ on the second build")
print(f"  {len(grew)} get longer -- the ones that would accumulate")
for title, a, b in grew[:10]:
    print(f"     {title:34} {a} -> {b} bytes")
if unstable and not grew:
    print(f"  examples that differ without growing: {unstable[:6]}")
