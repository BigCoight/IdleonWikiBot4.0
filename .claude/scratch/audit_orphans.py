"""Every page whose title names no item, and what it is really about.

A title that matches nothing is not proof the game dropped the item. The page's
own {{InfoItem}} call carries a description, and often an internalid, and both
can be matched against ItemData -- so this says, per page, whether the item is
gone or the page is simply titled something else. Read-only.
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
from idleonwikibot.core.wiki.item_page import first_call, parameter  # noqa: E402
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


items = [dict(one) for one in ask("Name,InternalName,Description,Type")]
for one in items:
    one["Name"] = H.unescape(one["Name"] or "")
    one["Description"] = H.unescape(one["Description"] or "")

known = {one["Name"] for one in items}
by_description: dict[str, list[dict]] = collections.defaultdict(list)
for one in items:
    if one["Description"]:
        by_description[one["Description"].strip()].append(one)

orphans = sorted(t for t in pages if t not in known)
print(f"{len(orphans)} item pages whose title names no item\n")

verdict: collections.Counter[str] = collections.Counter()
for title in orphans:
    call = first_call(pages[title])
    said = parameter(call[1], "description").strip() if call else ""
    match = by_description.get(said, []) if said else []
    # A page for the same item under another title is not a dropped item.
    others = [one for one in match if one["Name"] in pages]
    if match and others:
        what = f"DUPLICATE of [[{others[0]['Name']}]] ({others[0]['InternalName']})"
        verdict["a second page for an item that has one"] += 1
    elif match:
        what = f"RENAMED -- the item is now {match[0]['Name']} ({match[0]['InternalName']})"
        verdict["the item is on the wiki under no page, but exists"] += 1
    elif said:
        what = "no item carries this description"
        verdict["nothing in the game matches"] += 1
    else:
        what = "the page's infobox gives no description to match on"
        verdict["nothing to match on"] += 1
    print(f"   {title:34} {what}")

print()
for what, count in verdict.most_common():
    print(f"   {count:>4}  {what}")
