"""The five RNG Items pages onto Module:DungeonItems (table_swap.py does the work).

Each page holds one rarity's {{RNGItem}} boxes in a run; the call replaces the
run. The achievement and world that unlock an item are the editors' columns.

    python .claude/scratch/swap_dungeon_items.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGES = {"Common": "Grey", "Uncommon": "Green", "Rare": "Blue", "Epic": "Purple", "Legendary": "Orange"}
PARAMS = ["name", "desc", "increment", "rarity", "maxlvl", "achievement", "world"]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table(f"RNG Items ({colour})", f"rarity={rarity}|", f"{{{{#invoke:DungeonItems|items|rarity={rarity}}}}}",
          "items", "name", PARAMS, ["name", "desc", "increment", "rarity", "maxlvl"],
          f"items|rarity={rarity}|raw=1", template="RNGItem", region=True)
    for rarity, colour in PAGES.items()
]
keys = {f"items|rarity={rarity}|raw=1": [one["name"] for one in data["items"] if one["rarity"] == rarity]
        for rarity in PAGES}
doc = ("* <code>items</code>: row = the item's name; arguments are the box's own: <code>name</code>, "
       "<code>desc</code>, <code>increment</code>, <code>rarity</code>, <code>maxlvl</code>, <code>achievement</code>, "
       "<code>world</code>")
run("Dungeon Items", "Data:Dungeon Items Notes", tables, sys.argv[2], keys, notes_head("Dungeon Items", doc),
    str(ROOT / "wiki" / "Data_Dungeon_Items_Notes.wiki"), "--go" in sys.argv)
