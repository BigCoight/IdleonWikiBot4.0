"""Zenith Market's tables onto Module:ZenithMarket (table_swap.py does the work).

    python .claude/scratch/swap_zenith_market.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [Table("Zenith Market", "Cost to unlock", "{{#invoke:ZenithMarket|purchases}}", "purchases", "name",
          ["name", "bonus", "max", "cost"], ["name", "bonus", "max", "cost"], "purchases")]
keys = {"purchases": [" ".join(w.capitalize() for w in one["name"].split()) if one["name"].isupper() else one["name"] for one in data["purchases"]]}
doc = """* <code>purchases</code>: row = the purchase's name, words capitalised (True Zen); columns <code>name</code>, <code>bonus</code>, <code>max</code>, <code>cost</code>"""
run("Zenith Market", "Data:Zenith Market Notes", tables, sys.argv[2], keys, notes_head("Zenith Market", doc),
    str(ROOT / "wiki" / "Data_Zenith_Market_Notes.wiki"), "--go" in sys.argv)
