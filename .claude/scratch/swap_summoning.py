"""Summoning's eight upgrade tables onto Module:Summoning (table_swap.py does the work).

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
keys = {colour.lower(): [one["name"] for one in data["upgrades"] if one["colour"] == at]
        for at, colour in enumerate(COLOURS)}
doc = "\n".join(
    f"* <code>{colour.lower()}</code>: the {colour} Essence upgrades; row = the upgrade's name; columns "
    "<code>image</code>, <code>name</code>, <code>description</code>, <code>cost</code>, <code>max</code>"
    for colour in COLOURS
)
run("Summoning", "Data:Summoning Notes", tables, sys.argv[2], keys, notes_head("Summoning", doc),
    str(ROOT / "wiki" / "Data_Summoning_Notes.wiki"), "--go" in sys.argv)
