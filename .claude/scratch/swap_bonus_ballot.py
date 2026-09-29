"""The Bonus Ballot's bonuses onto Module:BonusBallot (table_swap.py does the work).

The Type column is the editors'. Rows pair by position: the wiki lists the
bonuses in the game's order, from entry 1.

    python .claude/scratch/swap_bonus_ballot.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Bonus Ballot", "Vote Bonus 1.png", "{{#invoke:BonusBallot|bonuses}}", "bonuses", "buff",
          ["image", "buff", "type"], ["image", "buff"], "bonuses", by_order=True),
]
keys = {"bonuses": [str(one["index"]) for one in data["bonuses"]]}
doc = "* <code>bonuses</code>: row = the bonus's number (1 to 34); columns <code>image</code>, <code>buff</code>, <code>type</code>"
run("Bonus Ballot", "Data:Bonus Ballot Notes", tables, sys.argv[2], keys, notes_head("Bonus Ballot", doc),
    str(ROOT / "wiki" / "Data_Bonus_Ballot_Notes.wiki"), "--go" in sys.argv)
