"""Testing the rule: unobtainable means no source row at all.

Evaluated over what the table would actually hold -- the bot's rows AND the
editors' manual ones -- because an item with a hand-written source is obtainable
however little the game's files say. The question is whether that reproduces the
203 the wiki marks today.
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


def load(p): return json.loads(p.read_text(encoding="utf-8"))
def tidy(s):
    return re.sub(r"\s+", " ", html.unescape(s or "").replace("\u2019", "'")).strip().casefold()


#: what the bot's table would hold: an item, if we derived any source for it
bot = {tidy(one["displayName"]) for one in load(REPO / "Item/Sources/SourceRepo.json").values()
       if one.get("displayName")}
#: and the same, counting only sources a player can actually use -- `Code` is
#: the game handing itself an item
usable = {tidy(one["displayName"])
          for one in load(REPO / "Item/Sources/SourceRepo.json").values()
          if one.get("displayName")
          and any(s["kind"] != "Code" for s in one["sources"])}
#: what the editors' table holds
manual = {tidy(one["Item"]) for one in load(HERE / "ExtraSourceData.json")}

cache = {tidy(one["Item"]): html.unescape(one["SourcesList"] or "")
         for one in load(HERE / "ItemSources.json")}
theirs = {k for k, v in cache.items() if "Unobtainable" in v}

print(f"the wiki marks {len(theirs)} items Unobtainable\n")

for label, sourced in (("any source we derive", bot),
                       ("any source a player can use (Code excluded)", usable)):
    ours = {k for k in cache if k not in sourced and k not in manual}
    agree = ours & theirs
    print(f"rule: no row, counting {label}")
    print(f"   we would mark {len(ours):,}")
    print(f"   {len(agree):,} of the wiki's {len(theirs)} agree")
    print(f"   {len(theirs - ours):,} it marks and we would not")
    print(f"   {len(ours - theirs):,} we would mark and it does not")
    print()
