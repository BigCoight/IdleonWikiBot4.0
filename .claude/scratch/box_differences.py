"""Our infobox against the article's, grouped by the row that differs.

A difference is either ours being wrong or the article being old, and which it
is cannot be told from a count -- so every one is printed under the row it is
in, with both values. Read-only.
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402
from infobox import read  # noqa: E402

WIKI = Wiki(DEFAULT_API)

picks = json.loads(pathlib.Path(".claude/scratch/type_pages.json").read_text(encoding="utf-8"))
wanted = [one for one in picks if one.get("live")]

#: Rows changed on purpose, counted apart so they do not hide the rest. The
#: Slab number is in the title, and the wiki's own table is stale.
DELIBERATE = {"Source"}

by_label: dict[str, list[tuple[str, str, str]]] = collections.defaultdict(list)
tally: collections.Counter[str] = collections.Counter()
for at, one in enumerate(wanted, start=1):
    title = one["name"]
    try:
        live = WIKI._call({"action": "parse", "format": "json", "page": title,
                           "prop": "text"})["parse"]["text"]["*"]
        ours = WIKI._call({"action": "parse", "format": "json", "title": title,
                           "text": "{{ItemInfobox}}", "contentmodel": "wikitext",
                           "prop": "text"}, post=True)["parse"]["text"]["*"]
    except WikiError as error:
        tally[f"could not read: {error}"] += 1
        continue
    my_title, mine = read(ours)
    their_title, theirs = read(live)
    if not mine:
        tally["ours drew no box"] += 1
        continue
    if not theirs:
        tally["article has no infobox"] += 1
        continue
    if re.sub(r"^\d+\s*", "", my_title) != re.sub(r"^\d+\s*", "", their_title):
        by_label["(title)"].append((title, my_title, their_title))
    differs = False
    for label in sorted(set(mine) | set(theirs)):
        if label in DELIBERATE:
            continue
        a, b = mine.get(label, "(absent)"), theirs.get(label, "(absent)")
        if a == b:
            continue
        differs = True
        by_label[label].append((title, a, b))
    tally["identical apart from Source and the Slab number"
          if not differs else "differs"] += 1
    if at % 40 == 0:
        print(f"  ...{at}/{len(wanted)}", file=sys.stderr)

print(f"{len(wanted)} item pages compared\n")
for what, count in tally.most_common():
    print(f"  {count:>4}  {what}")
print("\nDifferences by row:")
for label, found in sorted(by_label.items(), key=lambda kv: -len(kv[1])):
    print(f"\n=== {label}  ({len(found)})")
    for title, a, b in found[:8]:
        print(f"    {title}")
        print(f"       ours: {a[:110]}")
        print(f"      their: {b[:110]}")
    if len(found) > 8:
        print(f"    ... and {len(found) - 8} more")
