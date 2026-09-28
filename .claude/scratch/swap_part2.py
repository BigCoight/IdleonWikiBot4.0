"""Batch 4, part 2's configs: Legend Talents, Zenith Market and the Clamworks' promotions.

Writes one swap_<subject>.py and swap_<subject>_config.py per subject, in the
shape subject_check.py reads. Kept as one file so the three stay alike.

    python .claude/scratch/swap_part2.py
"""

import pathlib

HERE = pathlib.Path(__file__).resolve().parent

SUBJECTS = {
    "legend_talents": {
        "builder": "legend_talents_data", "module": "Module:LegendTalents", "calls": ["talents"],
        "title": "Legend Talents", "notes": "Data:Legend Talents Notes", "file": "Data_Legend_Talents_Notes.wiki",
        "keys": '{"talents": [one["name"] for one in data["talents"]]}',
        "tables": '[Table("Legend Talents", "Legend Talent 1.png", "{{#invoke:LegendTalents|talents}}", "talents", "name",\n'
                  '          ["image", "name", "description", "max"], ["name", "description", "max"], "talents")]',
        "doc": "* <code>talents</code>: row = the talent's name; columns <code>image</code>, <code>name</code>, <code>description</code>, <code>max</code>",
    },
    "zenith_market": {
        "builder": "zenith_market_data", "module": "Module:ZenithMarket", "calls": ["purchases"],
        "title": "Zenith Market", "notes": "Data:Zenith Market Notes", "file": "Data_Zenith_Market_Notes.wiki",
        "keys": '{"purchases": [" ".join(w.capitalize() for w in one["name"].split()) if one["name"].isupper() else one["name"] for one in data["purchases"]]}',
        "tables": '[Table("Zenith Market", "Cost to unlock", "{{#invoke:ZenithMarket|purchases}}", "purchases", "name",\n'
                  '          ["name", "bonus", "max", "cost"], ["name", "bonus", "max", "cost"], "purchases")]',
        "doc": "* <code>purchases</code>: row = the purchase's name, words capitalised (True Zen); columns <code>name</code>, <code>bonus</code>, <code>max</code>, <code>cost</code>",
    },
    "clamworks": {
        "builder": "clamworks_data", "module": "Module:Clamworks", "calls": ["promotions"],
        "title": "The Clamworks", "notes": "Data:Clamworks Notes", "file": "Data_Clamworks_Notes.wiki",
        "keys": '{"promotions": [str(one["level"]) for one in data["promotions"]]}',
        "tables": '[Table("The Clamworks", "+1 Grade for 2 Gallery Slots", "{{#invoke:Clamworks|promotions}}", "promotions", "level",\n'
                  '          ["level", "effect"], ["level", "effect"], "promotions", by_order=True)]',
        "doc": "* <code>promotions</code>: row = the level (1 to 9); columns <code>level</code>, <code>effect</code>",
    },
}

for subject, s in SUBJECTS.items():
    box = s["notes"].removeprefix("Data:").removesuffix(" Notes")
    (HERE / f"swap_{subject}_config.py").write_text(
        f'"""{s["title"]}: what subject_check.py builds and drafts."""\n'
        f'BUILDER = "{s["builder"]}"\nMODULE = "{s["module"]}"\nCALLS = {s["calls"]!r}\n', encoding="utf-8")
    (HERE / f"swap_{subject}.py").write_text(f'''"""{s["title"]}'s tables onto {s["module"]} (table_swap.py does the work).

    python .claude/scratch/swap_{subject}.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = {s["tables"]}
keys = {s["keys"]}
doc = """{s["doc"]}"""
run("{box}", "{s["notes"]}", tables, sys.argv[2], keys, notes_head("{box}", doc),
    str(ROOT / "wiki" / "{s["file"]}"), "--go" in sys.argv)
''', encoding="utf-8")
print("written")
