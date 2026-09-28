"""Cooking's meals onto Module:Cooking (table_swap.py does the work).

The wiki lists the meals in the game's order, some by older names (Head Chef
Bread for Chef Geustloaf), so rows pair by position.

    python .claude/scratch/swap_cooking.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Cooking", "!Name!!Effect!!Flavor Text", "{{#invoke:Cooking|meals}}", "meals", "name",
          ["name", "effect", "flavour"], ["name", "effect", "flavour"], "meals", by_order=True),
]
keys = {"meals": [one["name"] for one in data["meals"]]}
doc = "* <code>meals</code>: row = the meal's name as the game spells it; columns <code>name</code>, <code>effect</code>, <code>flavour</code>"
run("Cooking", "Data:Cooking Notes", tables, sys.argv[2], keys, notes_head("Cooking", doc),
    str(ROOT / "wiki" / "Data_Cooking_Notes.wiki"), "--go" in sys.argv)
