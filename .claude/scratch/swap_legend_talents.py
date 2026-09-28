"""Legend Talents's tables onto Module:LegendTalents (table_swap.py does the work).

    python .claude/scratch/swap_legend_talents.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [Table("Legend Talents", "Legend Talent 1.png", "{{#invoke:LegendTalents|talents}}", "talents", "name",
          ["image", "name", "description", "max"], ["name", "description", "max"], "talents")]
keys = {"talents": [one["name"] for one in data["talents"]]}
doc = """* <code>talents</code>: row = the talent's name; columns <code>image</code>, <code>name</code>, <code>description</code>, <code>max</code>"""
run("Legend Talents", "Data:Legend Talents Notes", tables, sys.argv[2], keys, notes_head("Legend Talents", doc),
    str(ROOT / "wiki" / "Data_Legend_Talents_Notes.wiki"), "--go" in sys.argv)
