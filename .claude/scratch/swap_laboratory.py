"""The Laboratory's nodes onto Module:Laboratory (table_swap.py does the work).

    python .claude/scratch/swap_laboratory.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Laboratory", "Animal Farm Lab Bonus.png", "{{#invoke:Laboratory|nodes}}", "nodes", "name",
          ["image", "name", "effect"], ["image", "name", "effect"], "nodes"),
]
keys = {"nodes": [one["name"] for one in data["nodes"]]}
doc = "* <code>nodes</code>: row = the node's name; columns <code>image</code>, <code>name</code>, <code>effect</code>"
run("Laboratory", "Data:Laboratory Notes", tables, sys.argv[2], keys, notes_head("Laboratory", doc),
    str(ROOT / "wiki" / "Data_Laboratory_Notes.wiki"), "--go" in sys.argv)
