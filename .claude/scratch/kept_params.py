"""What the pages that keep an old infobox pass to it.

Dropping the KEEP list means {{ItemInfobox}} has to carry whatever those calls
carried, so this counts every parameter they use.
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, ".claude/scratch")
from idleonwikibot.core.wiki.item_page import closes_at, first_call  # noqa: E402

pages = json.loads(pathlib.Path("item-pages/pages.json").read_text(encoding="utf-8"))

KEEP = ("infostamp", "infocard", "fishingaccessory")
used: dict[str, collections.Counter[str]] = {k: collections.Counter() for k in KEEP}
examples: dict[str, dict[str, tuple[str, str]]] = {k: {} for k in KEEP}
count: collections.Counter[str] = collections.Counter()

for title, text in pages.items():
    found = first_call(text)
    if found is None:
        continue
    name, call, _, _ = found
    low = name.lower()
    if low not in KEEP:
        continue
    count[low] += 1
    body = call[2:-2]
    depth = 0
    part, parts = "", []
    i = 0
    while i < len(body):
        pair = body[i:i + 2]
        if pair in ("{{", "[["):
            depth += 1
            part += pair
            i += 2
            continue
        if pair in ("}}", "]]"):
            depth -= 1
            part += pair
            i += 2
            continue
        if body[i] == "|" and depth == 0:
            parts.append(part)
            part = ""
            i += 1
            continue
        part += body[i]
        i += 1
    parts.append(part)
    for one in parts[1:]:
        key, sep, value = one.partition("=")
        key = key.strip().lower() if sep else "(positional)"
        used[low][key] += 1
        if key not in examples[low] and value.strip():
            examples[low][key] = (title, value.strip()[:70])

for kind in KEEP:
    print(f"=== {{{{{kind}}}}} on {count[kind]} pages")
    for key, n in used[kind].most_common():
        where = examples[kind].get(key)
        shown = f"   e.g. {where[0]}: {where[1]}" if where else ""
        print(f"   {key:22} {n:>5}{shown}")
    print()
