"""The Death Bringer's Grimoire onto Module:Grimoire (table_swap.py does the work).

The bone each upgrade costs and the Notes are the editors' columns.

    python .claude/scratch/swap_grimoire.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Death Bringer", "|+ All Grimoire upgrades", "{{#invoke:Grimoire|upgrades}}", "upgrades", "name",
          ["image", "name", "bonus", "bone", "requires", "max", "note"], ["image", "name", "bonus", "bone", "requires", "max"],
          "upgrades"),
]
keys = {"upgrades": [one["name"] for one in data["upgrades"]]}
doc = ("* <code>upgrades</code>: row = the upgrade's name; columns <code>image</code>, <code>name</code>, "
       "<code>bonus</code>, <code>bone</code>, <code>requires</code>, <code>max</code>, <code>note</code>")
run("Grimoire", "Data:Grimoire Notes", tables, sys.argv[2], keys, notes_head("Grimoire", doc),
    str(ROOT / "wiki" / "Data_Grimoire_Notes.wiki"), "--go" in sys.argv)
