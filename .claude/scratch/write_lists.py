"""Build the new text for the list pages that convert whole.

Writes one file per page for `wiki-edit-once` to send, and refuses any page
whose conversion left a query behind -- a page half converted is worse than one
not converted, because the half that stayed queries a table with nothing in it.
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from convert_lists import convert  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
OUT = pathlib.Path(".claude/scratch/lists")
OUT.mkdir(exist_ok=True)

WANTED = ["Shirts", "Pants", "Shoes", "Pendants", "Trophies", "Keychains",
          "Trapping", "Worship", "Breeding", "Resources", "Food", "Consumables",
          "Misc Items", "Statues", "Upgrades"]

ready = []
for title in WANTED:
    body = WIKI.read(title)
    if body is None:
        print(f"{title}: missing")
        continue
    new, problems, changed = convert(title, body)
    if problems:
        print(f"{title}: REFUSED, {len(problems)} section(s) left: {problems[0][:60]}")
        continue
    if not changed:
        print(f"{title}: nothing to convert")
        continue
    if "cargo_query" in new:
        print(f"{title}: REFUSED, a query survived the conversion")
        continue
    # Every table the page drew has to still be drawn by something.
    calls = new.count("{{ItemTable")
    if calls != changed:
        print(f"{title}: REFUSED, {changed} sections became {calls} calls")
        continue
    path = OUT / (re.sub(r"[^\w]+", "_", title) + ".wiki")
    path.write_text(new, encoding="utf-8")
    ready.append((title, path, len(body), len(new), changed))
    print(f"{title:14} {len(body):>6} -> {len(new):>5} bytes, {changed} call(s)")

print(f"\n{len(ready)} page(s) ready in {OUT}")
pathlib.Path(".claude/scratch/lists_ready.txt").write_text(
    "\n".join(f"{t}\t{p}" for t, p, *_ in ready) + "\n", encoding="utf-8")
