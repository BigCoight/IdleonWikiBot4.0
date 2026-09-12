"""Compare every row of the live ItemData table against the data page it came from.

Read-only. The point of stage 1: publish the table and prove it says what the
bot meant, before anything on the wiki reads it.
"""

from __future__ import annotations

import collections
import html
import json
import math
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)
SOURCE = pathlib.Path(
    r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\exported\1.21\wiki\Item-data.json"
)
#: The data page's field names against the table's column names.
COLUMN = {
    "internalName": "InternalName", "name": "Name", "nameKey": "NameKey",
    "slabOrder": "SlabOrder", "Type": "Type", "typeGen": "TypeGen",
    "kind": "Kind", "craftCategory": "CraftCategory", "description": "Description",
    "sellPrice": "SellPrice", "itemClass": "ItemClass", "level": "Level",
    "levelReqToCraft": "LevelReqToCraft", "levelReqToEquip": "LevelReqToEquip",
    "weaponPower": "WeaponPower", "defence": "Defence", "strength": "Strength",
    "agility": "Agility", "wisdom": "Wisdom", "luck": "Luck", "speed": "Speed",
    "reach": "Reach", "upgradeSlotsLeft": "UpgradeSlotsLeft",
    "maxCharge": "MaxCharge", "skill": "Skill", "skillPower": "SkillPower",
    "family": "Family", "rarity": "Rarity", "tier": "Tier", "order": "Ordering",
    "misc1": "Misc1", "misc2": "Misc2",
}

rows = json.loads(SOURCE.read_text(encoding="utf-8"))["items"]
mine = {one["internalName"]: one for one in rows}

live: dict[str, dict[str, str]] = {}
at = 0
fields = ",".join(COLUMN.values())
while True:
    got = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "ItemData",
        "fields": fields, "limit": "500", "offset": str(at),
    }).get("cargoquery", [])
    if not got:
        break
    for one in got:
        live[one["title"]["InternalName"]] = one["title"]
    at += len(got)

print(f"live rows {len(live):,} | source rows {len(mine):,}")
print(f"  in the source, absent from the table : {len(set(mine) - set(live))}")
print(f"  in the table, absent from the source : {len(set(live) - set(mine))}")


def same(want: object, got: object) -> bool:
    """Whether a stored value says what the data page said.

    Cargo hands everything back as text and a Float comes back with its point
    on, so the comparison is by value rather than by spelling.
    """
    if want is None:
        return got in (None, "")
    if isinstance(want, int | float):
        # Cargo hands a Float back as a formatted decimal -- `0.0000012` for a
        # double whose shortest exact spelling is `1.2000000000000002e-06` --
        # so the two agree to within a unit in the last place and disagree as
        # strings. Measured across 4,139 chances: the worst relative error is
        # 3.1e-16, against a double epsilon of 2.2e-16. A tolerance is the
        # right test; exact equality would report 833 differences that are not.
        try:
            return math.isclose(float(got), float(want), rel_tol=1e-12)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            return False
    # Cargo's API returns text HTML-escaped -- an apostrophe comes back as
    # `&#039;` -- and trims trailing whitespace. Neither is what is stored, so
    # neither is a difference: unescape before comparing.
    return str(want).strip() == html.unescape(str(got or "")).strip()


wrong: collections.Counter[str] = collections.Counter()
examples: dict[str, tuple[str, object, object]] = {}
for key, want in mine.items():
    got = live.get(key)
    if got is None:
        continue
    for field, column in COLUMN.items():
        if not same(want.get(field), got.get(column)):
            wrong[field] += 1
            examples.setdefault(field, (key, want.get(field), got.get(column)))

print(f"\nfields disagreeing: {len(wrong)}")
for field, count in wrong.most_common():
    key, want, got = examples[field]
    print(f"  {field:18} {count:5} rows | e.g. {key}: meant {want!r}, stored {got!r}")
if not wrong:
    print("  none -- every field of every row matches the data page")
