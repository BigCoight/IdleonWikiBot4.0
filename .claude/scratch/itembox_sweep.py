"""Every item list the main page links, and what state it is in.

Read-only. Says which pages still query the drained `Items` table, which have
moved to {{ItemTable}}, and whether each renders anything at all.
"""

from __future__ import annotations

import collections
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)

text = WIKI.read("Template:Mainpage/ItemsBox") or ""
#: `{{Mainpage/ListItem|page|label|example}}`, whose first argument is the page.
listed = re.findall(r"\{\{Mainpage/ListItem\|([^|}]+)", text)
pages: list[str] = []
for one in listed:
    page = one.split("#", 1)[0].strip()
    if page and page not in pages:
        pages.append(page)

print(f"{len(listed)} entries in the box, over {len(pages)} pages\n")

tally: collections.Counter[str] = collections.Counter()
for title in pages:
    body = WIKI.read(title)
    if body is None:
        print(f"   {title:22} MISSING")
        tally["missing"] += 1
        continue
    old = body.count("tables=Items")
    new = body.count("{{ItemTable")
    try:
        html = WIKI._call({"action": "parse", "format": "json", "page": title,
                           "prop": "text"})["parse"]["text"]["*"]
    except WikiError as error:
        print(f"   {title:22} could not render: {error}")
        tally["error"] += 1
        continue
    tables = re.findall(r"<table.*?</table>", html, re.S)
    rows = sum(len(re.findall(r"<tr>", one)) - 1 for one in tables)
    empty = sum(1 for one in tables if len(re.findall(r"<tr>", one)) <= 1)
    what = "moved" if new and not old else ("old" if old else "neither")
    tally[what] += 1
    if empty:
        tally["has an empty table"] += 1
    print(f"   {title:22} {what:8} old={old} new={new}  "
          f"{len(tables)} tables, {rows} rows"
          f"{', ' + str(empty) + ' EMPTY' if empty else ''}"
          f"{'  LUA ERROR' if 'Lua error' in html else ''}")

print()
for what, count in tally.most_common():
    print(f"   {count:>3}  {what}")
