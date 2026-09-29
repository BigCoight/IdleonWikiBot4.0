"""The Star Signs page's three charts onto Module:StarSigns (table_swap.py does the work).

Each chart's tab holds {{Starsigns/head}} and a run of {{Starsigns/row}} calls
(positional: #, name, bonus, cost, notes); the call replaces the run. The #
(a sign's place on the chart) and the notes are the editors' columns.

    python .claude/scratch/swap_star_signs.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
CHARTS = {"Chronus": (0, 33), "Hydron": (34, 63), "Seraph": (64, 93)}
MARKERS = {"Chronus": "Chronus=", "Hydron": "Hydron=", "Seraph": "Seraph="}
COLUMNS = ["1", "2", "3", "4", "5"]
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Star Signs", MARKERS[chart], f"{{{{#invoke:StarSigns|signs|chart={chart}}}}}", "signs", "2",
          COLUMNS, ["2", "3", "4"], f"signs|chart={chart}|raw=1", template="Starsigns/row", region=True,
          drops=("Unknown",))
    for chart in CHARTS
]
keys = {f"signs|chart={chart}|raw=1": [one["name"] for one in data["signs"] if low <= one["index"] <= high]
        for chart, (low, high) in CHARTS.items()}
doc = ("* <code>signs</code>: row = the sign's name; arguments are the row's own, by position: <code>1</code> "
       "(the # on its chart), <code>2</code> (name), <code>3</code> (bonus), <code>4</code> (cost), "
       "<code>5</code> (notes)")
run("Star Signs", "Data:Star Signs Notes", tables, sys.argv[2], keys, notes_head("Star Signs", doc),
    str(ROOT / "wiki" / "Data_Star_Signs_Notes.wiki"), "--go" in sys.argv)
