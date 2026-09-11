"""For each unlinkable drop source, what the wiki actually calls it. Read-only.

Tries the obvious spellings first and falls back to the wiki's own search, so
the answer is a page that exists rather than a name that looks plausible.
"""

from __future__ import annotations

import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)

WANTED = [
    "Small Fish", "Medium Fish", "Large Fish", "Shark", "Plunder Cranny",
    "Kelp Forest", "Void", "Starfire", "Prehistrium", "Plat", "Marble",
    "Lustre", "Iron", "Gold", "Godshard", "Fractalfly", "Evertree", "Dreadlo",
    "Dementia", "Copper", "Butterflies", "Fruitflies", "Bumble Bee",
    "Fire Forge", "Cinder Forge", "Equinox Willow", "Effervescent Eucalyptus",
    "Ancient Seaweed", "Litter Nest", "Fractal Nest", "Equinox Nest",
    "RIP Tide", "Verminous", "Demon Hound", "Valenslime", "Potluck",
    "Summer Spirit", "Bort The Cornhusk", "Golden Giftmas Box",
    "Big Ol Giftmas Box", "IdleOn 4th Anniversary", "IdleOn 5th Anniversary",
]

SKILLS = ["Mining", "Fishing", "Choppin", "Catching", "Trapping", "Worship",
          "Spelunking", "Smithing", "Breeding"]

SUFFIX = ["", " Vein", " Tree", " Nest", " Ore", "s", " Spot"]


def exist(titles: list[str]) -> dict[str, bool]:
    out: dict[str, bool] = {}
    titles = [one for one in titles if one and len(one) < 250]
    for start in range(0, len(titles), 50):
        query = WIKI._call({
            "action": "query", "format": "json", "prop": "info",
            "titles": "|".join(titles[start : start + 50]),
        })["query"]
        back = {one["to"]: one["from"] for one in query.get("normalized", [])}
        for page in query["pages"].values():
            title = page["title"]
            out[back.get(title, title)] = "missing" not in page
    return out


print("skill pages:")
for name, there in sorted(exist(SKILLS).items()):
    print(f"    {'page' if there else 'NOT '}  {name}")

candidates = []
for one in WANTED:
    for suffix in SUFFIX:
        candidates.append(one + suffix)
found = exist(candidates)

print("\nper source:")
for one in WANTED:
    hits = [one + suffix for suffix in SUFFIX if found.get(one + suffix)]
    if hits:
        print(f"    {one:28} -> {hits}")
    else:
        got = WIKI._call({
            "action": "query", "format": "json", "list": "search",
            "srsearch": one, "srlimit": "4",
        })["query"]["search"]
        print(f"    {one:28} -> ?  search: {[h['title'] for h in got]}")
