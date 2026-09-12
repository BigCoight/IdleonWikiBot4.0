"""Our set effects against the wiki's hand-written ones. Read-only.

`{{InfoItem}}` carries a `#switch` from set name to effect sentence, typed by
editors. Ours is the game's sentence with its mark filled in. They should agree,
and where they do not one of them is wrong about the game.
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WIKI = Wiki(DEFAULT_API)


def filled(effect: str, bonus: float) -> str:
    """The game's sentence with its mark replaced by the number it stands for.

    `{` is the bonus itself and `}` is the bonus as a multiplier -- 25 becomes
    `1.25` -- which is how the game writes a percentage increase either way.
    """
    whole = int(bonus) if float(bonus).is_integer() else bonus
    multiplier = 1 + float(bonus) / 100
    shown = f"{multiplier:g}"
    return effect.replace("{", str(whole)).replace("}", shown)


text = WIKI.read("Template:InfoItem") or ""
found = re.search(r"#switch:\{\{\{setname\|\}\}\}\|(.*?)\}\}</format>", text, re.S)
theirs: dict[str, str] = {}
for part in found.group(1).split("|"):
    if "=" in part and not part.startswith("#default"):
        name, _, said = part.partition("=")
        theirs[name.strip()] = said.strip()
print(f"the wiki names {len(theirs)} sets")

rows, at = [], 0
while True:
    got = WIKI._call({
        "action": "cargoquery", "format": "json", "tables": "ItemSets",
        "fields": "SetName,Bonus,Effect", "limit": "500", "offset": str(at),
    }).get("cargoquery", [])
    if not got:
        break
    rows += [one["title"] for one in got]
    at += len(got)

ours = {one["SetName"]: filled(one["Effect"], float(one["Bonus"])) for one in rows}
print(f"we name {len(ours)} sets\n")

agree = [one for one in ours if one in theirs and ours[one] == theirs[one]]
differ = [one for one in ours if one in theirs and ours[one] != theirs[one]]
only_ours = sorted(set(ours) - set(theirs))
only_theirs = sorted(set(theirs) - set(ours))

print(f"identical sentence : {len(agree)}")
for one in sorted(agree):
    print(f"    {one:12} {ours[one]}")
print(f"\ndiffer : {len(differ)}")
for one in sorted(differ):
    print(f"    {one:12} ours    {ours[one]!r}")
    print(f"    {'':12} theirs  {theirs[one]!r}")
print(f"\nonly we have : {only_ours}")
for one in only_ours:
    print(f"    {one:12} {ours[one]}")
print(f"\nonly they have : {only_theirs}")
