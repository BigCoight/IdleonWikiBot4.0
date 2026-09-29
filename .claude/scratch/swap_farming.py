"""Farming's seed, land rank and sticker tables onto Module:Farming (table_swap.py does the work).

A seed's Notes (the level it needs, as the editors word it) is the editors'
column, carried on Data:Farming Notes.

    python .claude/scratch/swap_farming.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Farming", "Base Evolution Chance", "{{#invoke:Farming|seeds}}", "seeds", "name",
          ["name", "evolve", "crops", "note"], ["name", "evolve", "crops"], "seeds"),
    Table("Farming", "Land Rank Icon Rank 1.png", "{{#invoke:Farming|landRanks}}", "landRanks", "name",
          ["image", "rank", "name", "value", "bonus"], ["rank", "name", "value", "bonus"], "landRanks"),
    Table("Farming", "! Sticker !! Seed Type", "{{#invoke:Farming|stickers}}", "stickers", "name",
          ["name", "seed", "bonus"], ["name", "seed", "bonus"], "stickers"),
]
keys = {"seeds": [" ".join(w.capitalize() for w in one["name"].split()) + " Seed" for one in data["seeds"]],
        "landRanks": [one["name"] for one in data["landRanks"]],
        "stickers": [one["name"] for one in data["stickers"]]}
doc = """* <code>seeds</code>: row = the seed's name (Basic Seed); columns <code>name</code>, <code>evolve</code>, <code>crops</code>, <code>note</code>
* <code>landRanks</code>: row = the upgrade's name; columns <code>image</code>, <code>rank</code>, <code>name</code>, <code>value</code>, <code>bonus</code>
* <code>stickers</code>: row = the sticker's name; columns <code>name</code>, <code>seed</code>, <code>bonus</code>"""
run("Farming", "Data:Farming Notes", tables, sys.argv[2], keys, notes_head("Farming", doc),
    str(ROOT / "wiki" / "Data_Farming_Notes.wiki"), "--go" in sys.argv)
