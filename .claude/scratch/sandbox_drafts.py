"""Draft the list pages that did not convert cleanly, into the sandbox.

Read-only against the articles: it reads each one, converts what it can, and
writes the result to a sandbox subpage for a person to look at. The article is
not touched.

{{ItemTable}} only reads Cargo, so a draft carrying it stores nothing -- a
sandbox page filling a live table is how the same row ends up in it twice.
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
SANDBOX = "User:BigCoight/sandbox/"
OUT = pathlib.Path(".claude/scratch/drafts")
OUT.mkdir(exist_ok=True)

LEFT = ["Obols", "Rings", "Premium Armor", "Quest Items", "Storage",
        "Mining", "Choppin", "Fishing", "Catching"]

rows = []
for title in LEFT:
    body = WIKI.read(title)
    if body is None:
        print(f"{title}: missing")
        continue
    new, problems, changed = convert(title, body)
    if not changed:
        print(f"{title:15} nothing converted, {len(problems)} left -- no draft")
        continue
    left = new.count("cargo_query")
    # A draft must not fill a live Cargo table. The article's own
    # {{Sources/datarow}} calls would store their rows a second time from the
    # sandbox, so they come out and the draft says how many.
    from idleonwikibot.core.wiki import item_page as _ip
    stores = new.count(_ip.DATAROW)
    if stores:
        at = 0
        while True:
            at = new.find(_ip.DATAROW, at)
            if at < 0:
                break
            new = new[:at] + new[_ip.closes_at(new, at):]
        note = ("<!-- Draft. " + str(stores) + " {{Sources/datarow}} call(s) "
                "left out: a sandbox page must not fill a live Cargo table. "
                "They stay on the article. -->")
        new = note + "\n" + new
    path = OUT / (re.sub(r"[^\w]+", "_", title) + ".wiki")
    path.write_text(new, encoding="utf-8")
    rows.append((SANDBOX + title, path))
    print(f"{title:15} {changed:>2} converted, {left} query left, "
          f"{len(body):>6} -> {len(new):>6} bytes")
    for one in problems:
        print(f"                   left: {one[:76]}")

pathlib.Path(".claude/scratch/drafts_ready.txt").write_text(
    "".join(f"{t}\t{p}\n" for t, p in rows), encoding="utf-8", newline="\n")
print(f"\n{len(rows)} draft(s) to write under {SANDBOX}")
