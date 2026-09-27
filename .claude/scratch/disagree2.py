"""The same comparison, with the two systematic naming differences folded in.

The raw pass called 800 items disagreements. Most were not: we name the
specific place a thing comes from and the wiki links the hub page for its
system, and we prefix a gem shop entry where the wiki does not. Neither is a
difference about the game.

A source counts as matched here if EITHER its own name is among their links, OR
the hub page for its kind is. What survives that is a candidate worth reading.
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

#: the page the wiki links for a whole system, against the kind we give it
HUB = {
    "Vendor": {"vendors"},
    "GemShop": {"gem shop"},
    "PostOffice": {"post office"},
    "Recipe": {"smithing", "anvil"},
    "AnvilProduce": {"smithing", "anvil"},
    "Quest": {"quests"},
    "Refinery": {"refinery", "construction"},
    "FlurboShop": {"dungeons", "flurbo shop"},
    "SkullShop": {"dungeons", "skull shop"},
    "WeeklyShop": {"world boss", "weekly boss"},
    "TaskUnlock": {"tasks/unlocks", "tasks"},
    "Bundle": {"gem shop"},
    "Code": {"unobtainable"},
}


def load(p): return json.loads(p.read_text(encoding="utf-8"))
def tidy(s):
    return re.sub(r"\s+", " ", html.unescape(s or "").replace("\u2019", "'")).strip().casefold()


def names(source):
    """Every string this source could reasonably be called."""
    said = tidy(source.get("name") or "")
    out = {said} if said else set()
    #: we write `gem shop: marvelous obol stack`; the wiki writes the tail alone
    if ":" in said:
        out.add(said.split(":", 1)[1].strip())
    out |= HUB.get(source.get("kind") or "", set())
    return {one for one in out if one}


ours = {}
for one in load(REPO / "Item/Sources/SourceRepo.json").values():
    if one.get("displayName"):
        ours.setdefault(tidy(one["displayName"]), []).extend(one["sources"])

theirs = {}
for one in load(HERE / "ItemSources.json"):
    theirs[tidy(one["Item"])] = {
        tidy(link.split("|")[0].split("#")[0])
        for link in re.findall(r"\[\[([^\]]+)\]\]", html.unescape(one["SourcesList"] or ""))
    }

shared = sorted(set(ours) & set(theirs))
agree = 0
unmatched: Counter[str] = Counter()
items = []
for item in shared:
    yours = theirs[item]
    if not yours:
        continue
    loose = [s for s in ours[item] if not (names(s) & yours)]
    if not loose:
        agree += 1
    else:
        items.append((item, loose))
        unmatched.update(f"{s['kind']}: {tidy(s.get('name') or '(unnamed)')}" for s in loose)

print(f"{len(shared):,} items both sides describe")
print(f"  {agree:,} where every source we name is accounted for by the wiki")
print(f"  {len(items):,} where at least one of ours is not\n")
print("what we claim that the wiki does not, after folding the naming:")
for name, n in unmatched.most_common(18):
    print(f"   {n:>4}  {name}")
print(f"\n  {len(unmatched):,} distinct unmatched sources in all")
