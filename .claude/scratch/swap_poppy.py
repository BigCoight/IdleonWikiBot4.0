"""Poppy's upgrade tables onto Module:Poppy (table_swap.py does the work).

    python .claude/scratch/swap_poppy.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

PAGE = "Poppy the Kangaroo Mouse's Fish Pond"
ROOT = pathlib.Path(__file__).resolve().parents[2]

data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table(PAGE, "Poppy_Upgrade_1.png", "{{#invoke:Poppy|upgrades}}", "upgrades", "name",
          ["image", "name", "effect"], ["name", "effect"], "upgrades"),
    Table(PAGE, "Poppy_Tar Upgrade_1.png", "{{#invoke:Poppy|tarUpgrades}}", "tarUpgrades", "name",
          ["image", "name", "effect"], ["name", "effect"], "tarUpgrades"),
    Table(PAGE, "Poppy_Bonus_1.png", "{{#invoke:Poppy|bonuses}}", "bonuses", "bonus",
          ["image", "bonus"], ["bonus"], "bonuses", by_order=True),
    Table(PAGE, "Poppy Megafish 1.png", "{{#invoke:Poppy|megas}}", "megas", "name",
          ["image", "name", "effect"], ["name", "effect"], "megas"),
]
keys = {"upgrades": [one["name"] for one in data["upgrades"]],
        "tarUpgrades": [one["name"] for one in data["tarUpgrades"]],
        "bonuses": [str(at) for at in range(1, len(data["bonuses"]) + 1)],
        "megas": [one["name"] for one in data["megas"]]}
doc = """* <code>upgrades</code>: row = the upgrade's name; columns <code>image</code>, <code>name</code>, <code>effect</code>
* <code>tarUpgrades</code>: row = the Tar Pit upgrade's name; columns <code>image</code>, <code>name</code>, <code>effect</code>
* <code>bonuses</code>: row = the bonus's place, 1 to 7; columns <code>image</code>, <code>bonus</code>
* <code>megas</code>: row = the reward's name (Squid Megafish); columns <code>image</code>, <code>name</code>, <code>effect</code>"""
run("Poppy", "Data:Poppy Notes", tables, sys.argv[2], keys, notes_head("Poppy", doc),
    str(ROOT / "wiki" / "Data_Poppy_Notes.wiki"), "--go" in sys.argv)
