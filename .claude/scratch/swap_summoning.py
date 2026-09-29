"""Summoning's eight upgrade tables and eight stones' battles onto Module:Summoning (table_swap.py does the work).

Two colours each have an upgrade named Another Slot, so each colour is its own
notes table.

    python .claude/scratch/swap_summoning.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
COLOURS = ["White", "Green", "Yellow", "Blue", "Purple", "Red", "Cyan", "Teal"]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
columns = ["image", "name", "description", "cost", "max"]
tables = [
    Table("Summoning", f"{colour} Essence Upgrades", f"{{{{#invoke:Summoning|upgrades|colour={colour}}}}}",
          colour.lower(), "name", columns, columns, f"upgrades|colour={colour}")
    for colour in COLOURS
]
BATTLE = ["Name", "Enemy", "BonusID", "BonusQty", "Essence", "Difficulty"]
# The monster's name is the wiki's picture name (Piggo_Idle.gif), so Enemy is the
# editors' column.
tables += [
    Table("Summoning", f"Essence={colour}|", f"{{{{#invoke:Summoning|battles|colour={colour}}}}}",
          f"{colour.lower()}Battles", "Name", BATTLE, ["Name", "BonusID", "BonusQty", "Essence", "Difficulty"],
          f"battles|colour={colour}|raw=1", template="SummoningBattle/Row")
    for colour in COLOURS
]
keys = {colour.lower(): [one["name"] for one in data["upgrades"] if one["colour"] == at]
        for at, colour in enumerate(COLOURS)}
for at, colour in enumerate(COLOURS):
    stone = next((one for one in data["stones"] if one["stone"] == at), None)
    named = {one["at"]: one["name"] for one in data["battles"]}
    keys[f"{colour.lower()}Battles"] = [named[one] for one in (stone["opponents"] if stone else [])]
doc = "\n".join(
    f"* <code>{colour.lower()}</code>: the {colour} Essence upgrades; row = the upgrade's name; columns "
    "<code>image</code>, <code>name</code>, <code>description</code>, <code>cost</code>, <code>max</code>"
    for colour in COLOURS
) + "\n" + "\n".join(
    f"* <code>{colour.lower()}Battles</code>: the {colour} stone's battles; row = the opponent's name; columns "
    "<code>Name</code>, <code>Enemy</code> (the monster's picture name), <code>BonusID</code>, <code>BonusQty</code>, "
    "<code>Essence</code>, <code>Difficulty</code>"
    for colour in COLOURS
)
run("Summoning", "Data:Summoning Notes", tables, sys.argv[2], keys, notes_head("Summoning", doc),
    str(ROOT / "wiki" / "Data_Summoning_Notes.wiki"), "--go" in sys.argv)
