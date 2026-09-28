"""Sneaking's tables onto Module:Sneaking (table_swap.py does the work).

The Jade Emporium's Notes are the editors' column. Farming's
Scientist Blobulyte table reads the Emporium's Science upgrades, so its notes
sit on Data:Sneaking Notes too.

    python .claude/scratch/swap_sneaking.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Sneaking", "{{Icons|Lesser Symbol|", "{{#invoke:Sneaking|symbols}}", "symbols", "item",
          ["item", "bonus"], ["item", "bonus"], "symbols"),
    Table("Sneaking", "!#!!Boss!!Loot Table", "{{#invoke:Sneaking|floors}}", "floors", "floor",
          ["floor", "boss", "loot", "stealth", "door", "coins", "exp"],
          ["floor", "boss", "loot", "stealth", "door", "coins", "exp"], "floors"),
    Table("Sneaking", "Max values before multipliers are applied|Description", "{{#invoke:Sneaking|gems}}", "gems", "item",
          ["item", "description", "drop", "source"], ["item", "description", "drop", "source"], "gems"),
    Table("Sneaking", "!Pristine Charm!!Bonus", "{{#invoke:Sneaking|pristine}}", "pristine", "charm",
          ["charm", "bonus"], ["charm", "bonus"], "pristine", per_row=2),
    Table("Sneaking", "!Character !!Floor", "{{#invoke:Sneaking|untie}}", "untie", "character",
          ["character", "floor"], ["character", "floor"], "untie"),
    Table("Sneaking", "!Upgrade!!Bonus", "{{#invoke:Sneaking|upgrades}}", "upgrades", "upgrade",
          ["upgrade", "bonus", "cost"], ["upgrade", "bonus", "cost"], "upgrades"),
    Table("Sneaking", "!Bonus!!Description!!Price!!Notes", "{{#invoke:Sneaking|emporium}}", "emporium", "bonus",
          ["bonus", "description", "price", "note"], ["bonus", "description", "price"], "emporium"),
    Table("Sneaking", "!Name!!Drop Rate!!Source", "{{#invoke:Sneaking|helmets}}", "helmets", "name",
          ["name", "drop", "source"], ["name", "drop", "source"], "helmets"),
    Table("Sneaking", "colspan='4'|Nunchaku", "{{#invoke:Sneaking|weapons}}", "weapons", "item",
          ["item", "base", "drop", "source"], ["item", "base", "drop", "source"], "weapons"),
    Table("Sneaking", "!Item!!Description!!Drop Rate!!Source", "{{#invoke:Sneaking|charms}}", "charms", "item",
          ["item", "description", "drop", "source"], ["item", "description", "drop", "source"], "charms"),
    Table("Farming", "!Image !!Name !! Bonus", "{{#invoke:Sneaking|scientist}}", "scientist", "name",
          ["image", "name", "bonus"], ["name", "bonus"], "scientist"),
]
science = [one["name"] for one in data["emporium"] if "Science" in one["name"]]
gem_rank = {one["name"]: (one["drops"][0]["rank"] if one["drops"] else 0, one["drops"][0]["floor"] if one["drops"] else 0)
            for one in data["gems"]}
keys = {"floors": [str(one["floor"]) for one in data["floors"]],
        "gems": sorted(gem_rank, key=lambda name: gem_rank[name]),
        "pristine": [one["name"] for one in data["pristine"]],
        "symbols": [one["name"] for one in data["symbols"]],
        "untie": [str(one["slot"] + 1) for one in data["twins"] if one["slot"] > 0],
        "upgrades": [one["name"] for one in data["upgrades"]],
        "emporium": [one["name"] for one in data["emporium"]],
        "helmets": [one["name"] for one in data["hats"]],
        "weapons": [one["name"] for kind in (1, 2, 0) for one in data["hands"] if one["hand"] == kind],
        "charms": [one["name"] for one in data["charms"]],
        "scientist": science}
doc = """* <code>floors</code>: row = the floor's number (1 to 12); columns <code>floor</code>, <code>boss</code>, <code>loot</code>, <code>stealth</code>, <code>door</code>, <code>coins</code>, <code>exp</code>
* <code>untie</code>: row = the character's number (2 to 12); columns <code>character</code>, <code>floor</code>
* <code>upgrades</code>: row = the upgrade's name; columns <code>upgrade</code>, <code>bonus</code>, <code>cost</code>
* <code>emporium</code>: row = the Jade Emporium upgrade's name; columns <code>bonus</code>, <code>description</code>, <code>price</code>, <code>note</code>
* <code>scientist</code> (on [[Farming]]): row = the Science upgrade's name; columns <code>image</code>, <code>name</code>, <code>bonus</code>
* <code>helmets</code>: row = the helmet's name; columns <code>name</code>, <code>drop</code>, <code>source</code>
* <code>weapons</code>: row = the weapon's or glove's name; columns <code>item</code>, <code>base</code>, <code>drop</code>, <code>source</code>
* <code>gems</code>: row = the gemstone's name; columns <code>item</code>, <code>description</code>, <code>drop</code>, <code>source</code>
* <code>symbols</code>: row = the symbol's name; columns <code>item</code>, <code>bonus</code>
* <code>pristine</code>: row = the pristine charm's name; columns <code>charm</code>, <code>bonus</code>
* <code>charms</code>: row = the charm's name; columns <code>item</code>, <code>description</code>, <code>drop</code>, <code>source</code>"""
run("Sneaking", "Data:Sneaking Notes", tables, sys.argv[2], keys, notes_head("Sneaking", doc),
    str(ROOT / "wiki" / "Data_Sneaking_Notes.wiki"), "--go" in sys.argv)
