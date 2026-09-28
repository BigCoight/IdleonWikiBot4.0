"""Weekly Battles' tasks and actions onto Module:WeeklyBattles (table_swap.py does the work).

Rows pair by position: the wiki lists tasks and each type's actions in the
game's order.

    python .claude/scratch/swap_weekly_battles.py DATA.json DRAFTS.json [--go]
"""

import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from table_swap import Table, notes_head, run  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
TYPES = {"ATTACK": "Attack", "BUFF": "Buff", "MISC": "Misc"}
data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
tables = [
    Table("Weekly Battles", "|+List Of Possible Tasks", "{{#invoke:WeeklyBattles|tasks}}", "tasks", "task",
          ["task", "description"], ["task", "description"], "tasks", by_order=True),
] + [
    Table("Weekly Battles", f"|+List Of Possible {word} Actions", f"{{{{#invoke:WeeklyBattles|actions|type={kind}}}}}",
          f"{kind.lower()}Actions", "action", ["action"], ["action"], f"actions|type={kind}", by_order=True)
    for kind, word in TYPES.items()
]
keys = {"tasks": [str(at) for at in range(1, len(data["tasks"]) + 1)]}
for kind in TYPES:
    keys[f"{kind.lower()}Actions"] = [str(at) for at, one in enumerate(data["actions"], 1) if one["type"] == kind]
doc = """* <code>tasks</code>: row = the task's number (1 to 25); columns <code>task</code>, <code>description</code>
* <code>attackActions</code>, <code>buffActions</code>, <code>miscActions</code>: row = the action's number in the game's list of all actions; column <code>action</code>"""
run("Weekly Battles", "Data:Weekly Battles Notes", tables, sys.argv[2], keys, notes_head("Weekly Battles", doc),
    str(ROOT / "wiki" / "Data_Weekly_Battles_Notes.wiki"), "--go" in sys.argv)
