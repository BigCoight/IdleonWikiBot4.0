"""Worship's prayers onto Module:Worship (table_swap.py does the work).

    python .claude/scratch/swap_worship.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
COLUMNS = ["wave", "prayer", "bonus", "bonusRange", "curse", "curseRange"]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Worship", "|+ Prayers", "{{#invoke:Worship|prayers}}", "prayers", "prayer", COLUMNS, COLUMNS, "prayers"),
]
keys = {"prayers": [one["name"] for one in data["prayers"]]}
doc = ("* <code>prayers</code>: row = the prayer's name; columns <code>wave</code>, <code>prayer</code>, "
       "<code>bonus</code>, <code>bonusRange</code>, <code>curse</code>, <code>curseRange</code>")
run("Worship", "Data:Worship Notes", tables, sys.argv[2], keys, notes_head("Worship", doc),
    str(ROOT / "wiki" / "Data_Worship_Notes.wiki"), "--go" in sys.argv)
