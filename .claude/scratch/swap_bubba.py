"""Bubba's tables onto Module:Bubba (table_swap.py does the work).

    python .claude/scratch/swap_bubba.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

PAGE = "Bubba the Chonky Seal's Arctic Market of Meats"
ROOT = pathlib.Path(__file__).resolve().parents[2]

data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table(PAGE, "BubbaUpgrade1.png", "{{#invoke:Bubba|upgrades}}", "upgrades", "name",
          ["image", "name", "effect"], ["name", "effect"], "upgrades"),
    Table(PAGE, "Bubba Gift 1.png", "{{#invoke:Bubba|gifts}}", "gifts", "name",
          ["image", "name", "description"], ["name", "description"], "gifts"),
    Table(PAGE, "Bubba Bonus 1.png", "{{#invoke:Bubba|bonuses}}", "bonuses", "bonus",
          ["image", "bonus"], ["bonus"], "bonuses", by_order=True),
]
keys = {
    "upgrades": [one["name"] for one in data["upgrades"]],
    "gifts": [one["name"] for one in data["gifts"]],
    "bonuses": [str(one["index"]) for one in data["bonuses"]],
}
doc = """* <code>upgrades</code>: row = the upgrade's name; columns <code>image</code>, <code>name</code>, <code>effect</code>
* <code>gifts</code>: row = the gift's name; columns <code>image</code>, <code>name</code>, <code>description</code>
* <code>bonuses</code>: row = the bonus's number (1 to 7); columns <code>image</code>, <code>bonus</code>"""
run("Bubba", "Data:Bubba Notes", tables, sys.argv[2], keys, notes_head("Bubba", doc),
    str(ROOT / "wiki" / "Data_Bubba_Notes.wiki"), "--go" in sys.argv)
