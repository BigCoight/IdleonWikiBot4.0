"""Breeding's genetics, territories and arena rewards onto Module:Breeding (table_swap.py does the work).

The territories' names, their spice pictures and the Arena's rounds are the
editors' columns. The spices table names no game row; each territory's forage
amount is its own, so rows pair by it. The Arena table pairs by position.

    python .claude/scratch/swap_breeding.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Breeding", "Genetic!!Type!!Cooldown", "{{#invoke:Breeding|genetics}}", "genetics", "genetic",
          ["genetic", "type", "cooldown", "effects"], ["genetic", "type", "cooldown", "effects"], "genetics"),
    Table("Breeding", "|+ Territory Fights", "{{#invoke:Breeding|territories}}", "territories", "group",
          ["territory", "group", "health", "enemies"], ["group", "health", "enemies"], "territories"),
    Table("Breeding", "|+ Territory & Spices", "{{#invoke:Breeding|spices}}", "spices", "forage",
          ["territory", "forage", "spice"], ["territory", "forage", "spice"], "spices", match_on="forage",
          strict=("territory", "spice")),
    Table("Breeding", "!Rounds Defeated!!Reward Unlocked", "{{#invoke:Breeding|arena}}", "arena", "reward",
          ["rounds", "reward"], ["rounds", "reward"], "arena", by_order=True),
]
keys = {"genetics": [one["name"] for one in data["genes"]],
        "territories": [one["group"] for one in data["territories"]],
        "spices": [one["group"] for one in data["territories"]],
        "arena": [str(int(one["rank"]) + 1) for one in data["arena"]]}
doc = """* <code>genetics</code>: row = the gene's name; columns <code>genetic</code>, <code>type</code>, <code>cooldown</code>, <code>effects</code>
* <code>territories</code>: row = the fight's group name; columns <code>territory</code>, <code>group</code>, <code>health</code>, <code>enemies</code>
* <code>spices</code>: row = the fight's group name; columns <code>territory</code>, <code>forage</code>, <code>spice</code>
* <code>arena</code>: row = the reward's number (1 to 16); columns <code>rounds</code>, <code>reward</code>"""
run("Breeding", "Data:Breeding Notes", tables, sys.argv[2], keys, notes_head("Breeding", doc),
    str(ROOT / "wiki" / "Data_Breeding_Notes.wiki"), "--go" in sys.argv)
