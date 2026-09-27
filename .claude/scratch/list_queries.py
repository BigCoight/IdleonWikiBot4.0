"""Every item-list query on the wiki, and the columns each asks for.

One template can only replace them all if the columns cluster. This finds the
pages using each row template, reads the query that feeds it, and says which
fields it selects. Read-only.
"""

from __future__ import annotations

import collections
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

WIKI = Wiki(DEFAULT_API)

ROWS = [
    "Armorrow", "ChatRingrow", "Foodrow", "Miscrow", "Nametagrow", "Obolrow",
    "Questitemrow", "Resourcerow", "Statuerow", "Toolrow", "Trophyrow",
    "Upgraderow", "Weaponrow", "keychainrow",
]

#: `field=alias` pairs inside a query's `fields=`.
FIELD = re.compile(r"([A-Za-z_][\w.]*)\s*=\s*(\w+)")

using: dict[str, list[str]] = {}
for row in ROWS:
    try:
        got = WIKI._call({"action": "query", "format": "json", "list": "embeddedin",
                          "eititle": f"Template:InfoItem/{row}", "einamespace": "0",
                          "eilimit": "500"})
        using[row] = [one["title"] for one in got["query"]["embeddedin"]]
    except WikiError as error:
        print(f"{row}: {error}")

pages = sorted({one for many in using.values() for one in many})
print(f"{len(pages)} article(s) carry one of these lists\n")
for row, many in sorted(using.items(), key=lambda kv: -len(kv[1])):
    print(f"   {len(many):>3}  InfoItem/{row:14} {many[:6]}")

print("\nreading each page's queries...")
columns: collections.Counter[str] = collections.Counter()
per_row: dict[str, set[str]] = collections.defaultdict(set)
wheres: list[str] = []
queries = 0
for title in pages:
    text = WIKI.read(title)
    if text is None:
        continue
    for block in re.findall(r"\{\{#cargo_query:(.*?)\n\}\}", text, re.S):
        if "InfoItem/" not in block:
            continue
        queries += 1
        which = re.search(r"template=InfoItem/(\w+)", block)
        fields = re.search(r"\|fields=(.*?)\n", block, re.S)
        where = re.search(r"\|where=(.*?)\n", block, re.S)
        if where:
            wheres.append(where.group(1).strip())
        if not fields:
            continue
        for _source, alias in FIELD.findall(fields.group(1)):
            columns[alias] += 1
            if which:
                per_row[which.group(1)].add(alias)

print(f"{queries} queries\n")
print("column, and how many queries ask for it:")
for alias, n in columns.most_common():
    print(f"   {n:>3}  {alias}")

print("\ncolumns per row template:")
for row, cols in sorted(per_row.items()):
    print(f"   InfoItem/{row:14} {len(cols):>2}: {' '.join(sorted(cols))}")

print("\nwhere clauses, distinct shapes:")
for one in sorted({re.sub(r'"[^"]*"', '"…"', w) for w in wheres}):
    print(f"   {one}")
