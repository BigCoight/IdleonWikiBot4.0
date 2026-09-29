"""The Clamworks's tables onto Module:Clamworks (table_swap.py does the work).

    python .claude/scratch/swap_clamworks.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [Table("The Clamworks", "+1 Grade for 2 Gallery Slots", "{{#invoke:Clamworks|promotions}}", "promotions", "level",
          ["level", "effect"], ["level", "effect"], "promotions", by_order=True)]
# The module draws on to level 15, the last row's multiplier rising past the game's rows.
keys = {"promotions": [str(level) for level in range(1, 16)]}
doc = """* <code>promotions</code>: row = the level (1 to 9); columns <code>level</code>, <code>effect</code>"""
run("Clamworks", "Data:Clamworks Notes", tables, sys.argv[2], keys, notes_head("Clamworks", doc),
    str(ROOT / "wiki" / "Data_Clamworks_Notes.wiki"), "--go" in sys.argv)
