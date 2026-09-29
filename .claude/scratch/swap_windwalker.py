"""The Wind Walker page's tables onto Module:WindWalker (table_swap.py does the work).

The Abominations table and the six Compass tabs are the game's throughout (the
abominations' HP, weaknesses and upgrades; each upgrade's text and the costs the
module computes), so each is replaced whole. The Fighter tab's commented-out
Abomination Slayer rows go with it: the game has no abomination for them.

    python .claude/scratch/swap_windwalker.py DATA.json DRAFTS.json [--go]
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_windwalker_config import GROUPS  # noqa: E402
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = "Wind Walker"
#: Each Compass tab's caption on the page, by the game's group.
CAPTIONS = {"Misc": "Misc.", "Elemental": "Elemental Path", "Fighter": "Fighter Path", "Survival": "Survival Path",
            "Nomadic": "Nomadic Path", "Abomination": "Abominations"}


def whole(marker: str, call: str, name: str) -> Table:
    return Table(PAGE, marker, "{{#invoke:WindWalker|" + call + "}}", name, "", [], [], call, whole=True)


tables = [whole("|+ Abominations", "abominations", "abominations")]
tables += [whole(f"|+{CAPTIONS[group]}\n", f"compass|group={group}", f"compass{group}") for group in GROUPS]
doc = "\n".join(
    ["* <code>abominations</code>: row = the abomination's name as the game writes it; columns <code>area</code>, "
     "<code>name</code>, <code>hp</code>, <code>weakness</code>, <code>bonus</code>, <code>dust</code>"]
    + [f"* <code>compass{group}</code>: row = the upgrade's name; columns <code>name</code>, <code>text</code>, "
       "<code>cost</code>, <code>max</code>" for group in GROUPS])
run("Wind Walker", "Data:Wind Walker Notes", tables, sys.argv[2], {}, notes_head("Wind Walker", doc),
    str(ROOT / "wiki" / "Data_Wind_Walker_Notes.wiki"), "--go" in sys.argv)
