"""Parse every uploaded demo page and report anything broken. Read-only."""

from __future__ import annotations

import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
ROOT = "User:BigCoight/sandbox/"
pages = json.loads(pathlib.Path(".claude/scratch/type_pages.json").read_text(encoding="utf-8"))

bad: list[str] = []
reds: collections.Counter[str] = collections.Counter()
notes = collections.Counter(one["note"] for one in pages)
for at, one in enumerate(pages, start=1):
    html = WIKI._call({"action": "parse", "format": "json",
                       "page": ROOT + one["name"], "prop": "text"})["parse"]["text"]["*"]
    if re.search(r"scribunto-error", html) or 'class="error"' in html:
        flat = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))
        bad.append(f"{one['name']} ({one['type']}): {flat[:160]}")
    for red in re.findall(r'title="([^"]+) \(page does not exist\)"', html):
        reds[red] += 1
    if at % 50 == 0:
        print(f"  ...{at}/{len(pages)}")

print(f"\n{len(pages) - len(bad)} of {len(pages)} render clean")
for one in bad[:15]:
    print("  FAIL", one)
print("\nhow each page's infobox was handled:")
for note, count in notes.most_common():
    print(f"    {count:4}  {note}")
print(f"\n{len(reds)} distinct red links across all pages; most common:")
for red, count in reds.most_common(15):
    print(f"    {count:4}  {red}")
