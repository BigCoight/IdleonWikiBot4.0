"""The Arcane Cultist's Tesseract onto Module:Tesseract (table_swap.py does the work).

The tachyon each upgrade costs is the editors' column.

    python .claude/scratch/swap_tesseract.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Arcane Cultist", "|+ All Tesseract upgrades", "{{#invoke:Tesseract|upgrades}}", "upgrades", "name",
          ["image", "name", "bonus", "tachyon", "requires", "max"], ["image", "name", "bonus", "tachyon", "requires", "max"],
          "upgrades"),
]
keys = {"upgrades": [one["name"] for one in data["upgrades"]]}
doc = ("* <code>upgrades</code>: row = the upgrade's name; columns <code>image</code>, <code>name</code>, "
       "<code>bonus</code>, <code>tachyon</code>, <code>requires</code>, <code>max</code>")
run("Tesseract", "Data:Tesseract Notes", tables, sys.argv[2], keys, notes_head("Tesseract", doc),
    str(ROOT / "wiki" / "Data_Tesseract_Notes.wiki"), "--go" in sys.argv)
