"""Orion's upgrade table onto Module:Orion (table_swap.py does the work).

    python .claude/scratch/swap_orion.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

PAGE = "Orion the Great Horned Owl's Feather Enterprise"
ROOT = pathlib.Path(__file__).resolve().parents[2]

data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table(PAGE, "Orion Upgrade 1.png", "{{#invoke:Orion|upgrades}}", "upgrades", "name",
          ["image", "name", "unlock", "effect"], ["name", "unlock", "effect"], "upgrades"),
    Table(PAGE, "Orion_Bonus_1.png", "{{#invoke:Orion|bonuses}}", "bonuses", "bonus",
          ["image", "bonus"], ["bonus"], "bonuses", by_order=True),
    Table(PAGE, "Orion Megafeather 1.png", "{{#invoke:Orion|megas}}", "megas", "name",
          ["image", "name", "effect"], ["name", "effect"], "megas"),
]
keys = {"upgrades": [one["name"] for one in data["upgrades"]],
        "bonuses": [str(at) for at in range(1, len(data["bonuses"]) + 1)],
        "megas": [one["name"] for one in data["megas"]]}
doc = """* <code>upgrades</code>: row = the upgrade's name; columns <code>image</code>, <code>name</code>, <code>unlock</code>, <code>effect</code>
* <code>bonuses</code>: row = the bonus's place, 1 to 6; columns <code>image</code>, <code>bonus</code>
* <code>megas</code>: row = the reward's name (Maple Megafeather); columns <code>image</code>, <code>name</code>, <code>effect</code>"""
run("Orion", "Data:Orion Notes", tables, sys.argv[2], keys, notes_head("Orion", doc),
    str(ROOT / "wiki" / "Data_Orion_Notes.wiki"), "--go" in sys.argv)
