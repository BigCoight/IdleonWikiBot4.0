"""What is on an item page that the rewrite would not put back.

Read-only. For every item page that exists, remove the blocks stage 6 would
regenerate and report whatever is left: that residue is content a person wrote,
and the rewrite has to carry it or it is gone.
"""

from __future__ import annotations

import collections
import html as H
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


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


def brace_block(text: str, at: int) -> int:
    """Where the `{{` starting at `at` closes."""
    depth, i = 0, at
    while i < len(text) - 1:
        if text[i : i + 2] == "{{":
            depth += 1
            i += 2
            continue
        if text[i : i + 2] == "}}":
            depth -= 1
            i += 2
            if depth == 0:
                return i
            continue
        i += 1
    return len(text)


#: Everything stage 6 regenerates, so its presence is not residue.
REGENERATED = re.compile(
    r"\{\{\s*(InfoItem|InfoStamp|InfoCard|Fishingaccessory|detdrops/head|detdrops"
    r"|detrecipe/tab|detrecipe|detrecipe/totals|stampdata|Statuedata|gfoodbonus"
    r"|Traps/row|Usedin|Vendoritem/head|Vendoritem/row)\b",
    re.I,
)

items = [one for one in pull("ItemData", "Name,SlabOrder")
         if one.get("SlabOrder") not in (None, "")]
titles = sorted({H.unescape(one["Name"]) for one in items if one["Name"]})
print(f"{len(titles):,} slab item titles")

live: dict[str, str | None] = {}
for start in range(0, len(titles), 50):
    live.update(WIKI.read_many(titles[start : start + 50]))
    if (start // 50) % 10 == 0:
        print(f"  read {min(start + 50, len(titles))}/{len(titles)}")

present = {t: v for t, v in live.items() if v}
print(f"{len(present):,} of them exist\n")

kinds: collections.Counter[str] = collections.Counter()
examples: dict[str, list[str]] = collections.defaultdict(list)
residue_pages: dict[str, str] = {}

for title, text in present.items():
    rest = text
    # strip every regenerated template call, brace-matched
    while True:
        found = REGENERATED.search(rest)
        if not found:
            break
        end = brace_block(rest, found.start())
        rest = rest[: found.start()] + rest[end:]
    # the drop table's closing `|}` and the traps table around Traps/row
    rest = re.sub(r"^\s*\|\}\s*$", "", rest, flags=re.M)
    rest = re.sub(r"\{\|\s*class=\"wikitable[^\n]*\n(?:[!|][^\n]*\n)*", "", rest)
    rest = re.sub(r"^\s*\|\+[^\n]*$", "", rest, flags=re.M)
    rest = re.sub(r"^\s*![^\n]*$", "", rest, flags=re.M)
    rest = rest.strip()
    if not rest:
        kinds["nothing but regenerated blocks"] += 1
        continue
    residue_pages[title] = rest
    for what, pattern in (
        ("a {{Sources/datarow}} call", r"\{\{Sources/datarow"),
        ("a category added by hand", r"\[\[Category:"),
        ("a gallery", r"<gallery"),
        ("a section heading", r"^==[^=]"),
        ("another template", r"\{\{\s*\w"),
    ):
        if re.search(pattern, rest, re.I | re.M):
            kinds[what] += 1
            if len(examples[what]) < 4:
                line = re.search(pattern, rest, re.I | re.M)
                examples[what].append(f"{title}: {rest[max(0,line.start()-30):line.start()+70]!r}")
    if not re.search(r"\{\{|\[\[Category|<gallery|^==", rest, re.M):
        kinds["plain prose"] += 1
        if len(examples["plain prose"]) < 5:
            examples["plain prose"].append(f"{title}: {rest[:90]!r}")

print(f"pages with nothing left over : {kinds['nothing but regenerated blocks']:,}")
print(f"pages with something left    : {len(residue_pages):,}\n")
for what, count in kinds.most_common():
    if what != "nothing but regenerated blocks":
        print(f"  {what:28} {count:,}")
for what in examples:
    print(f"\n--- {what}")
    for one in examples[what]:
        print(f"    {one[:170]}")

pathlib.Path(".claude/scratch/residue.json").write_text(
    json.dumps(residue_pages, ensure_ascii=False, indent=1), encoding="utf-8")
