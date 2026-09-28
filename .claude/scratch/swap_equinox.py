"""The Equinox's dream upgrades, dreams and nightmares onto Module:Equinox (table_swap.py does the work).

The upgrades' Unlocks column is the editors'. Dreams and nightmares pair by
position: the wiki lists them in the game's order.

    python .claude/scratch/swap_equinox.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
NIGHTMARES = 37
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Equinox", "!Upgrade!!Description!!Unlocks", "{{#invoke:Equinox|upgrades}}", "upgrades", "upgrade",
          ["upgrade", "description", "unlocks"], ["upgrade", "description"], "upgrades", by_order=True),
    Table("Equinox", "!№!!Dream!!Upgrade/Unlock", "{{#invoke:Equinox|dreams}}", "dreams", "dream",
          ["number", "dream", "reward"], ["number", "dream", "reward"], "dreams", by_order=True),
    Table("Equinox", "!Nightmare!!Upgrade/Unlock", "{{#invoke:Equinox|nightmares}}", "nightmares", "nightmare",
          ["nightmare", "reward"], ["nightmare", "reward"], "nightmares", by_order=True),
]
count = len(data["challenges"])
keys = {"upgrades": [one["name"] for one in data["upgrades"]],
        "dreams": [str(at) for at in range(1, min(count + 1, NIGHTMARES))],
        "nightmares": [str(at) for at in range(NIGHTMARES, count + 1)]}
doc = """* <code>upgrades</code>: row = the upgrade's name; columns <code>upgrade</code>, <code>description</code>, <code>unlocks</code>
* <code>dreams</code>: row = the challenge's number (1 to 36); columns <code>number</code>, <code>dream</code>, <code>reward</code>
* <code>nightmares</code>: row = the challenge's number (37 on); columns <code>nightmare</code>, <code>reward</code>"""
run("Equinox", "Data:Equinox Notes", tables, sys.argv[2], keys, notes_head("Equinox", doc),
    str(ROOT / "wiki" / "Data_Equinox_Notes.wiki"), "--go" in sys.argv)
