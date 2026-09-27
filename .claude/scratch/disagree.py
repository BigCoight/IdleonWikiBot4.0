"""Items where both sides name a source and the two do not agree.

The earlier pass only looked at items we had nothing for. This is the other
half, and the more dangerous one: a source we publish that is wrong is worse
than one we do not publish at all.

Compared on names, which is the only key the two share. A difference here is a
*candidate*, not a fault -- the two sides say things in different shapes, and
separating shape from substance is the point of the aggregates at the end.
"""

from __future__ import annotations

import html
import json
import pathlib
import re
from collections import Counter

HERE = pathlib.Path(__file__).parent / "wiki_tables"
REPO = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/exported/1.21/repo"
)


def load(path): return json.loads(path.read_text(encoding="utf-8"))
def tidy(s):
    return re.sub(r"\s+", " ", html.unescape(s or "").replace("\u2019", "'")).strip().casefold()


ours = {}
for one in load(REPO / "Item/Sources/SourceRepo.json").values():
    if one.get("displayName"):
        ours.setdefault(tidy(one["displayName"]), []).extend(one["sources"])

theirs = {}
for one in load(HERE / "ItemSources.json"):
    links = {tidy(link.split("|")[0].split("#")[0])
             for link in re.findall(r"\[\[([^\]]+)\]\]", html.unescape(one["SourcesList"] or ""))}
    theirs[tidy(one["Item"])] = links

shared = sorted(set(ours) & set(theirs))
print(f"{len(shared):,} items where both sides say something\n")

agree = 0
ours_only_counts: Counter[str] = Counter()
theirs_only_counts: Counter[str] = Counter()
items_ours_only: list[str] = []
items_theirs_only: list[str] = []

for item in shared:
    mine = {tidy(s["name"]) for s in ours[item] if s.get("name")}
    yours = theirs[item]
    if not mine or not yours:
        continue
    extra_mine = mine - yours
    extra_yours = yours - mine
    if not extra_mine and not extra_yours:
        agree += 1
        continue
    if extra_mine:
        items_ours_only.append(item)
        ours_only_counts.update(extra_mine)
    if extra_yours:
        items_theirs_only.append(item)
        theirs_only_counts.update(extra_yours)

print(f"  {agree:,} agree exactly on every named source")
print(f"  {len(items_ours_only):,} where WE name something they do not")
print(f"  {len(items_theirs_only):,} where THEY name something we do not")

print("\nthe sources WE name most often that they never do "
      "-- candidates for something we publish wrongly:")
for name, n in ours_only_counts.most_common(15):
    print(f"   {n:>4}  {name}")

print("\nthe sources THEY name most often that we never do:")
for name, n in theirs_only_counts.most_common(15):
    print(f"   {n:>4}  {name}")
