"""What the 570 unmatched items actually are.

The claim to test: `ItemSources` covers four families and `SourceRepo` only
holds one of them, so most of the shortfall is Cards, Stamps and Fishing rather
than a hole in our data.

Whatever survives that is the real gap, and it splits again -- an item we have
never heard of is a different problem from one we know and derived no source
for. The second is the `Unobtainable` question wearing a different hat.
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


def load(name: pathlib.Path) -> list | dict:
    return json.loads(name.read_text(encoding="utf-8"))


def tidy(name: str) -> str:
    """A name in the one form both sides can be compared in.

    The wiki stores an apostrophe as an entity and uses both kinds of quote;
    neither difference is a different item.
    """
    name = html.unescape(name or "").replace("\u2019", "'")
    return re.sub(r"\s+", " ", name).strip().casefold()


sources = load(REPO / "Item/Sources/SourceRepo.json")
items = load(REPO / "Item/ItemRepo.json")

#: every name we can offer, from the repo that has sources and the one that has
#: every item the game ships
with_sources = {tidy(one["displayName"]): one for one in sources.values()
                if one.get("displayName")}
all_items = {tidy(one.get("displayName") or "") for one in items.values()}
all_items.discard("")

cache = {tidy(one["Item"]) for one in load(HERE / "ItemSources.json")}
family = {}
for table in ("Items", "Cards", "Stamps", "Fishing_Accessories"):
    for one in load(HERE / f"{table}.json"):
        family.setdefault(tidy(one["name"]), table)

print(f"our SourceRepo names: {len(with_sources):,}")
print(f"our ItemRepo names:   {len(all_items):,}")
print(f"the wiki's cache:     {len(cache):,}\n")

unmatched = sorted(cache - set(with_sources))
print(f"unmatched against SourceRepo: {len(unmatched):,}")
print("  by family:", Counter(family.get(one, "not in any of the four")
                              for one in unmatched).most_common())

rest = [one for one in unmatched if family.get(one) == "Items"]
print(f"\nof those, {len(rest):,} are in the Items family -- the real gap")
known = [one for one in rest if one in all_items]
print(f"   {len(known):,} we DO know from ItemRepo, but derived no source for")
print(f"   {len(rest) - len(known):,} we do not know at all")
print(f"\n   known-but-sourceless, first 12: {known[:12]}")
print(f"   unknown, first 12: {[one for one in rest if one not in all_items][:12]}")

# ---- the question that decides stage 2 --------------------------------------
print("\n" + "=" * 68)
blob = {tidy(one["Item"]): html.unescape(one["SourcesList"] or "")
        for one in load(HERE / "ItemSources.json")}
unobtainable = {k for k, v in blob.items() if "Unobtainable" in v}

known_set = set(known)
print(f"the wiki marks {len(unobtainable):,} items Unobtainable")
print(f"  of the {len(known_set):,} we know but derived no source for, "
      f"{len(known_set & unobtainable):,} are marked Unobtainable")
print(f"  the other {len(known_set - unobtainable):,} the wiki says ARE obtainable "
      f"-- these are OUR gaps")
print()

#: what the wiki says the source is, for the ones it can name and we cannot
gaps = sorted(known_set - unobtainable)
kinds = Counter()
for one in gaps:
    said = blob.get(one, "")
    for link in re.findall(r"\[\[([^\]|]+)", said):
        kinds[link.split("#")[0]] += 1
print("what the wiki names as the source of our gaps, most common:")
for name, count in kinds.most_common(14):
    print(f"   {count:>4}  {name}")

print(f"\n  a few of the gaps: {gaps[:10]}")
