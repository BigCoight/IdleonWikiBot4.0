"""The Upgrade Vault's upgrades onto Module:UpgradeVault (table_swap.py does the work).

The cost cells (their totals follow no rule the game gives) and the Notes are
the editors' columns; each row's highlight is carried.

    python .claude/scratch/swap_upgrade_vault.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Upgrade Vault", "!Upgrade!!Bonus!!Cost!!Upgrades Required!!Notes", "{{#invoke:UpgradeVault|upgrades}}",
          "upgrades", "upgrade", ["upgrade", "bonus", "cost", "requires", "note"], ["upgrade", "bonus", "cost", "requires"],
          "upgrades", strict=("cost",)),
]
keys = {"upgrades": [one["name"] for one in data["upgrades"]]}
doc = ("* <code>upgrades</code>: row = the upgrade's name; columns <code>upgrade</code>, <code>bonus</code>, "
       "<code>cost</code>, <code>requires</code>, <code>note</code>; <code>row</code> is the row's highlight")
run("Upgrade Vault", "Data:Upgrade Vault Notes", tables, sys.argv[2], keys, notes_head("Upgrade Vault", doc),
    str(ROOT / "wiki" / "Data_Upgrade_Vault_Notes.wiki"), "--go" in sys.argv)
