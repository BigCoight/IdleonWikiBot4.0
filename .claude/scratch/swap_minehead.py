"""Mr Minehead's upgrade table onto Module:Minehead (table_swap.py does the work).

The Research Level Required column is not in the game's data the bot reads,
so it is the editors' column and carried on Data:Minehead Notes.

    python .claude/scratch/swap_minehead.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

PAGE = "Mr Minehead's Depth Charge"
ROOT = pathlib.Path(__file__).resolve().parents[2]

data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table(PAGE, "Minehead Upgrade 1.png", "{{#invoke:Minehead|upgrades}}", "upgrades", "name",
          ["image", "name", "max", "effect", "research"], ["name", "max", "effect", "research"], "upgrades"),
]
keys = {"upgrades": [one["name"] for one in data["upgrades"]]}
doc = """* <code>upgrades</code>: row = the upgrade's name; columns <code>image</code>, <code>name</code>, <code>max</code>, <code>effect</code>, <code>research</code> (the Research level it needs)"""
run("Minehead", "Data:Minehead Notes", tables, sys.argv[2], keys, notes_head("Minehead", doc),
    str(ROOT / "wiki" / "Data_Minehead_Notes.wiki"), "--go" in sys.argv)
