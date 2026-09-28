"""The Coral Reef family's tables onto Module:CoralReef (table_swap.py does the work).

The fish's coral and place, Coral Kid's unlocks and costs, and the Dancing
Corals' pictures and bonus cells (which say more than the game's text) are the
editors' columns, carried on Data:Coral Reef Notes. Fish pair by their POW
figure (the wiki lists them in another order); the others by position.

    python .claude/scratch/swap_coral_reef.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Coral Reef", "Coral Fishy Yellow.gif", "{{#invoke:CoralReef|fish}}", "fish", "pow",
          ["image", "coral", "place", "pow"], ["place", "pow"], "fish", match_on="pow",
          strict=("image",), rename={"coral": "coralName"}),
    Table("Coral Kid", "!Upgrade #||Effect", "{{#invoke:CoralReef|kid}}", "kid", "number",
          ["number", "effect", "unlock", "cost"], ["number", "effect", "unlock", "cost"], "kid", by_order=True),
    Table("Dancing Coral", "!Coral Type", "{{#invoke:CoralReef|dancing}}", "dancing", "cost",
          ["coral", "cost", "bonus"], ["coral", "cost", "bonus"], "dancing", by_order=True),
]
keys = {"fish": [str(one["index"]) for one in data["fish"]],
        "kid": [str(one["index"] + 1) for one in data["kid"]],
        "dancing": [str(one["index"] + 1) for one in data["dancing"]]}
doc = """* <code>fish</code>: row = the fish's number in the game (0 to 4); columns <code>image</code>, <code>coral</code>, <code>place</code>, <code>pow</code>
* <code>kid</code>: row = the upgrade's number (1 to 6); columns <code>number</code>, <code>effect</code>, <code>unlock</code>, <code>cost</code>
* <code>dancing</code>: row = the coral's number (1 to 9); columns <code>coral</code>, <code>cost</code>, <code>bonus</code>"""
run("Coral Reef", "Data:Coral Reef Notes", tables, sys.argv[2], keys, notes_head("Coral Reef", doc),
    str(ROOT / "wiki" / "Data_Coral_Reef_Notes.wiki"), "--go" in sys.argv)
