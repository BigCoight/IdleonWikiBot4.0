"""Multi Meritocracy's bonuses onto Module:MultiMeritocracy (table_swap.py does the work).

Rows pair by position: the wiki lists the bonuses in the game's order, from
entry 1.

    python .claude/scratch/swap_multi_meritocracy.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Multi Meritocracy", "Meritocracy Bonus 1.png", "{{#invoke:MultiMeritocracy|bonuses}}", "bonuses", "buff",
          ["image", "buff"], ["image", "buff"], "bonuses", by_order=True),
]
keys = {"bonuses": [str(one["index"]) for one in data["bonuses"]]}
doc = "* <code>bonuses</code>: row = the bonus's number (1 to 27); columns <code>image</code>, <code>buff</code>"
run("Multi Meritocracy", "Data:Multi Meritocracy Notes", tables, sys.argv[2], keys,
    notes_head("Multi Meritocracy", doc), str(ROOT / "wiki" / "Data_Multi_Meritocracy_Notes.wiki"), "--go" in sys.argv)
