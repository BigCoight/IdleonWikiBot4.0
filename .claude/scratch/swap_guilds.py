"""The guild bonuses onto Module:Guilds (table_swap.py does the work).

The page holds a run of {{guildbonus}} boxes and no table; the call replaces
the run. A box's form names a calculator in MediaWiki:Common.js, so it is the
editors' column.

    python .claude/scratch/swap_guilds.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
PARAMS = ["name", "bonus", "X1", "X2", "form", "mlvl", "gbR", "gbRLvl", "baseC", "incC"]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Guild Bonuses", "|name=Guild Gifts", "{{#invoke:Guilds|bonuses}}", "bonuses", "name",
          PARAMS, [param for param in PARAMS if param != "form"], "bonuses|raw=1", template="guildbonus", region=True),
]
keys = {"bonuses": [one["name"] for one in data["bonuses"]]}
doc = ("* <code>bonuses</code>: row = the bonus's name; arguments are the box's own: <code>name</code>, "
       "<code>bonus</code>, <code>X1</code>, <code>X2</code>, <code>form</code>, <code>mlvl</code>, <code>gbR</code>, "
       "<code>gbRLvl</code>, <code>baseC</code>, <code>incC</code>")
run("Guilds", "Data:Guilds Notes", tables, sys.argv[2], keys, notes_head("Guilds", doc),
    str(ROOT / "wiki" / "Data_Guilds_Notes.wiki"), "--go" in sys.argv)
