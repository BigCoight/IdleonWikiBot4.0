"""The pages whose title names no item, against the names that are close to it.

A title one letter out is a typo or an old spelling, not a dropped item, and the
difference matters: one wants a redirect, the other wants leaving alone.
Read-only.
"""

from __future__ import annotations

import collections
import difflib
import html as H
import json
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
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


by_name: dict[str, str] = {}
for one in ask("Name,InternalName"):
    by_name[H.unescape(one["Name"] or "")] = one["InternalName"]

known = [n for n in by_name if n]
orphans = sorted(t for t in pages if t not in by_name)

print(f"{len(orphans)} pages whose title names no item; nearest item name to each:\n")
close, far = [], []
for title in orphans:
    near = difflib.get_close_matches(title, known, n=2, cutoff=0.75)
    if near:
        score = difflib.SequenceMatcher(None, title, near[0]).ratio()
        mark = "TYPO/OLD SPELLING" if score >= 0.88 else "maybe"
        has_page = near[0] in pages
        print(f"   {title:32} {mark:18} {near[0]!r} ({by_name[near[0]]})"
              f"{'  -- which already has a page' if has_page else '  -- which has no page'}")
        (close if score >= 0.88 else far).append(title)
    else:
        far.append(title)
        print(f"   {title:32} {'no near name':18}")

print(f"\n{len(close)} look like a typo or an old spelling of a live item")
print(f"{len(far)} have no close name at all")
