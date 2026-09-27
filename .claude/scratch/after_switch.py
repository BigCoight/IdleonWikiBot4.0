"""The migrated wiki, after the module switch. Read-only.

Samples item pages as a reader loads them and checks the things that would have
gone wrong: a Lua error from the new table, a written source drawn twice by the
tables, an infobox that did not draw, a template left unexpanded.
"""

from __future__ import annotations

import collections
import html as H
import random
import re
import sys

sys.path.insert(0, ".claude/scratch")
sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def pages_using(template: str) -> list[str]:
    out, keep = [], ""
    while True:
        ask = {"action": "query", "format": "json", "list": "embeddedin",
               "eititle": template, "einamespace": "0", "eilimit": "500"}
        if keep:
            ask["eicontinue"] = keep
        got = WIKI._call(ask)
        out += [one["title"] for one in got["query"]["embeddedin"]]
        keep = got.get("continue", {}).get("eicontinue", "")
        if not keep:
            return out


migrated = pages_using("Template:ItemInfobox")
print(f"{len(migrated)} article(s) now call {{{{ItemInfobox}}}}")
print(f"{len(pages_using('Template:InfoItem'))} still call {{{{InfoItem}}}}")

random.seed(5)
sample = random.sample(migrated, 60)
tally: collections.Counter[str] = collections.Counter()
for title in sample:
    html = WIKI._call({"action": "parse", "format": "json", "page": title,
                       "prop": "text"})["parse"]["text"]["*"]
    if "Lua error" in html or "scribunto-error" in html:
        tally["LUA ERROR"] += 1
        found = re.search(r"Lua error[^<]{0,80}", html)
        print(f"   {title}: {found.group(0) if found else ''}")
        continue
    if "portable-infobox" not in html:
        tally["NO INFOBOX"] += 1
        print(f"   {title}: no infobox")
        continue
    if "{{" in html:
        tally["UNEXPANDED"] += 1
        print(f"   {title}: unexpanded template")
        continue
    # A source drawn twice by the two tables under the box.
    at = html.find("</aside>")
    body = html[at:] if at > 0 else html
    seen: collections.Counter[str] = collections.Counter()
    for table in re.findall(r"<table.*?</table>", body, re.S)[:2]:
        for row in re.findall(r"<tr>(.*?)</tr>", table, re.S):
            said = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", H.unescape(row))).strip()
            if said and not said.startswith("Source "):
                seen[said] += 1
    if any(n > 1 for n in seen.values()):
        tally["DOUBLED ROW"] += 1
        print(f"   {title}: {[s for s, n in seen.items() if n > 1][:2]}")
        continue
    tally["ok"] += 1

print()
for what, count in tally.most_common():
    print(f"   {count:>4}  {what}")
