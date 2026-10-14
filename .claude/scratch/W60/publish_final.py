"""Move the Pack Mule Crafter Guide to its own pages and update Module:PackMule.

    python .claude/scratch/W60/publish_final.py [--go]

In order, stopping at the first failure: the data page, the three guide pages (new), the guide section of
Tasks/Blunder Hills (links to them), then the module. The subpages are made while the old module still
draws; the module is updated last.
"""
import json
import subprocess
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

GO = "--go" in sys.argv
BASE = "Tasks/Blunder Hills/Pack Mule Guide"
W = ".claude/scratch/W60"
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def revid(title: str) -> int:
    g = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(g["query"]["pages"].values()))["revisions"][0]["revid"])


data = open(f"{W}/PackMule.data.final.json", encoding="utf8").read()
module = open(f"{W}/PackMule.final.lua", encoding="utf8", newline="").read().replace("\r\n", "\n")
base = {t: revid(t) for t in ("Module:PackMule/data.json", "Module:PackMule", "Tasks/Blunder Hills")}
print(base)
tasks = (w.read("Tasks/Blunder Hills") or "").replace("\r\n", "\n")
start, end = "==Pack Mule Crafter Guide==", "{{#invoke:Tasks|task|world=0|position=5|caption=Stamp Coolection}}"
assert tasks.count(start) == 1 and tasks.count(end) == 1
section = chr(10).join([
    "==Pack Mule Crafter Guide==",
    "The items to craft for each level of the task, and the materials they take, worked out from the game's anvil recipes. "
    f"See [[{BASE}/Fewest Materials|Fewest Materials]] and [[{BASE}/Lowest Level First|Lowest Level First]], with the levels on [[{BASE}|the guide's page]].",
    "", ""])
new_tasks = tasks[: tasks.index(start)] + section + tasks[tasks.index(end):]
print("Tasks/Blunder Hills", len(tasks), "->", len(new_tasks))
if not GO:
    raise SystemExit
if revid("Module:PackMule/data.json") != base["Module:PackMule/data.json"]:
    raise SystemExit("data moved")
w.edit("Module:PackMule/data.json", data, "Pack Mule Crafter lists: each recipe's own ingredients")
assert json.loads(w.read("Module:PackMule/data.json") or "") == json.loads(data)
print("data saved")
subprocess.run([sys.executable, f"{W}/guide_pages.py", "PackMule", BASE, "--go"], check=True, env={**__import__("os").environ, "PYTHONPATH": "."})
if revid("Tasks/Blunder Hills") != base["Tasks/Blunder Hills"]:
    raise SystemExit("Tasks/Blunder Hills moved")
w.edit("Tasks/Blunder Hills", new_tasks, "Pack Mule Crafter Guide: moved to its own pages")
assert (w.read("Tasks/Blunder Hills") or "").replace("\r\n", "\n").strip() == new_tasks.strip()
print("tasks saved")
if revid("Module:PackMule") != base["Module:PackMule"]:
    raise SystemExit("module moved")
w.edit("Module:PackMule", module, "Item displays on the items to craft and the materials needed, five cards to a row")
saved = (w.read("Module:PackMule") or "").replace("\r\n", "\n")
assert saved.strip() == module.strip()
open("wiki/Module_PackMule.lua", "w", encoding="utf8", newline="").write(saved)
print("module saved")
w.purge(["Tasks/Blunder Hills", BASE, f"{BASE}/Fewest Materials", f"{BASE}/Lowest Level First"])
