"""Research's observation, Posty Note and shape tables onto Module:Research (table_swap.py does the work).

Where each observation is found and the level each Posty Note unlocks at are
the editors' columns, carried on Data:Research Notes.

    python .claude/scratch/swap_research.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Research", "Research Observation 1.png", "{{#invoke:Research|observations}}", "observations", "name",
          ["name", "level", "roll", "hint", "found"], ["name", "level", "roll", "hint", "found"], "observations"),
    Table("Research", "Research Posty Note 1.png", "{{#invoke:Research|postyNotes}}", "postyNotes", "description",
          ["image", "description", "level"], ["description", "level"], "postyNotes", by_order=True),
    Table("Research", "Research Shape Purple Diamond.png", "{{#invoke:Research|shapes}}", "shapes", "name",
          ["image", "name", "effect"], ["name", "effect"], "shapes"),
]
keys = {"observations": [one["name"] for one in data["observations"]],
        "postyNotes": [str(one["index"] + 1) for one in data["postyNotes"]],
        "shapes": [one["name"] for one in data["shapes"]]}
doc = """* <code>observations</code>: row = the observation's name; columns <code>name</code>, <code>level</code>, <code>roll</code>, <code>hint</code>, <code>found</code>
* <code>postyNotes</code>: row = the note's number (1 to 14); columns <code>image</code>, <code>description</code>, <code>level</code>
* <code>shapes</code>: row = the shape's name; columns <code>image</code>, <code>name</code>, <code>effect</code>"""
run("Research", "Data:Research Notes", tables, sys.argv[2], keys, notes_head("Research", doc),
    str(ROOT / "wiki" / "Data_Research_Notes.wiki"), "--go" in sys.argv)
