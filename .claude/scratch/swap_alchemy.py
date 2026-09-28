"""The four cauldron pages' bubble cards onto Module:Alchemy (table_swap.py does the work).

Each page holds its cauldron's {{Bubble}} cards in a run; the call replaces the
run. A card's notes, and the crop and spice a bubble costs (the wiki's icon and
territory names), are the editors'.

    python .claude/scratch/swap_alchemy.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
CAULDRONS = ("Power Cauldron", "Quicc Cauldron", "High-IQ Cauldron", "Kazam Cauldron")
PARAMS = ["number", "name", "bonus", "material1", "icon1", "spice1", "material2", "matType", "baseCost",
          "x1", "x2", "func", "notes"]
GAME = ["number", "name", "bonus", "material1", "icon1", "spice1", "material2", "matType", "baseCost", "x1", "x2", "func"]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table(f"Alchemy/{cauldron}", "{{Bubble", f"{{{{#invoke:Alchemy|bubbles|cauldron={cauldron}}}}}",
          cauldron, "name", PARAMS, GAME, f"bubbles|cauldron={cauldron}|raw=1", template="Bubble", region=True,
          strict=("icon1", "spice1"))
    for cauldron in CAULDRONS
]
keys = {cauldron: [one["name"].replace("]", "²") for one in data["cauldrons"][cauldron]] for cauldron in CAULDRONS}
doc = "\n".join(
    f"* <code>{cauldron}</code>: row = the bubble's name as the game writes it (ROID RAGIN); arguments are the "
    "card's own: <code>name</code>, <code>bonus</code>, <code>material1</code>, <code>icon1</code>, "
    "<code>spice1</code>, <code>material2</code>, <code>matType</code>, <code>baseCost</code>, <code>x1</code>, "
    "<code>x2</code>, <code>func</code>, <code>notes</code>"
    for cauldron in CAULDRONS
)
run("Alchemy", "Data:Alchemy Notes", tables, sys.argv[2], keys, notes_head("Alchemy", doc),
    str(ROOT / "wiki" / "Data_Alchemy_Notes.wiki"), "--go" in sys.argv)
