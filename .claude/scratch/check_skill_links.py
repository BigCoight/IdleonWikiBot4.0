"""Does our [[page|name]] appear verbatim in the live page's drop table.

Read-only. Every drop row from a skilling node, on every item page that has a
hand-written drop table.
"""

from __future__ import annotations

import collections
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402
from idleonwikibot.core.wiki.data_pages import item_source_data  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

WIKI = Wiki(DEFAULT_API)
SECTIONS = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")

rows = json.loads(
    item_source_data(Source.for_version(Version("1.21", sections_root=SECTIONS)),
                     "1.21").text)["sources"]
linked = [one for one in rows
          if one.get("kind") == "Drop" and (one.get("page") or "").endswith("#Drops")]
print(f"{len(linked)} drop rows now carry a skill page")

names, at = {}, 0
while True:
    got = WIKI._call({"action": "cargoquery", "format": "json",
                      "tables": "ItemData", "fields": "InternalName,Name",
                      "limit": "500", "offset": str(at)}).get("cargoquery", [])
    if not got:
        break
    for one in got:
        names[one["title"]["InternalName"]] = html.unescape(one["title"]["Name"])
    at += len(got)

wanted: dict[str, set[str]] = collections.defaultdict(set)
for one in linked:
    wanted[one["item"]].add(f'[[{one["page"]}|{one["name"]}]]')

verdict: collections.Counter[str] = collections.Counter()
misses: list[str] = []
for item, links in wanted.items():
    title = names.get(item)
    if not title:
        verdict["no name"] += 1
        continue
    try:
        text = WIKI.read(title)
    except WikiError:
        text = None
    if not text:
        verdict["no page on the wiki"] += 1
        continue
    if "detdrops" not in text.lower():
        verdict["page has no drop table"] += 1
        continue
    for link in links:
        if link in text:
            verdict["link appears verbatim"] += 1
        else:
            verdict["link not on the page"] += 1
            if len(misses) < 12:
                theirs = re.findall(r"\{\{detdrops\|(\[\[[^\]]*\]\])", text, re.I)
                misses.append(f"    {title}: ours {link}\n        page has {theirs}")

for one in misses:
    print(one)
print()
for what, count in verdict.most_common():
    print(f"  {what:26} {count}")
