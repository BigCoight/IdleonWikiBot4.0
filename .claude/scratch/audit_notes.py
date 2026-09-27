"""Does the rewrite keep every notes= and every hand-written block.

Read-only. Two questions at once: the 17 pages that hold something the
templates do not regenerate, and whether `notes=` comes back byte for byte on
every page that has one.
"""

from __future__ import annotations

import collections
import contextlib
import html as H
import importlib
import io
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
sys.path.insert(0, ".claude/scratch")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

with contextlib.redirect_stdout(io.StringIO()):
    bd = importlib.import_module("build_demo")

WIKI = Wiki(DEFAULT_API)
residue = json.loads(pathlib.Path(".claude/scratch/residue.json").read_text(encoding="utf-8"))

print(f"=== the {len(residue)} pages holding something a person wrote\n")
for title, rest in sorted(residue.items()):
    kind = "REDIRECT" if rest.lstrip().upper().startswith("#REDIRECT") else "content"
    print(f"  [{kind}] {title}")
    print(f"      {re.sub(r'\s+', ' ', rest)[:150]}")

# --- notes, on every page that has one -----------------------------------
def pull(tables: str, fields: str, **kw: str) -> list[dict[str, str]]:
    rows, at = [], 0
    while True:
        got = WIKI._call({
            "action": "cargoquery", "format": "json", "tables": tables,
            "fields": fields, "limit": "500", "offset": str(at), **kw,
        }).get("cargoquery", [])
        if not got:
            break
        rows += [one["title"] for one in got]
        at += len(got)
    return rows


titles = sorted({H.unescape(one["Name"]) for one in pull("ItemData", "Name,SlabOrder")
                 if one.get("SlabOrder") not in (None, "") and one["Name"]})
live: dict[str, str | None] = {}
for start in range(0, len(titles), 50):
    live.update(WIKI.read_many(titles[start : start + 50]))

verdict: collections.Counter[str] = collections.Counter()
lost: list[str] = []
datarows_before = datarows_after = 0
for title, text in live.items():
    if not text:
        continue
    found = bd.first_call(text)
    if found is None or found[0].lower() != "infoitem":
        verdict["no {{InfoItem}} to take notes from"] += 1
        continue
    notes = bd.parameter(found[1], "notes")
    want = re.search(r"\|\s*notes\s*=", found[1])
    if not want:
        verdict["no notes= at all"] += 1
        continue
    if not notes.strip():
        verdict["notes= is empty"] += 1
        continue
    verdict["notes= has content"] += 1
    # every datarow inside it has to come back
    before = len(re.findall(r"\{\{Sources/datarow", found[1], re.I))
    after = len(re.findall(r"\{\{Sources/datarow", notes, re.I))
    datarows_before += before
    datarows_after += after
    # and the text itself has to be recoverable from the page
    if notes not in text:
        lost.append(title)

print(f"\n=== notes across {sum(verdict.values()):,} pages")
for what, count in verdict.most_common():
    print(f"  {what:34} {count:,}")
print(f"\n{{{{Sources/datarow}}}} calls inside notes: {datarows_before} on the page, "
      f"{datarows_after} recovered")
print(f"notes that do not come back exactly: {len(lost)} {lost[:5]}")
