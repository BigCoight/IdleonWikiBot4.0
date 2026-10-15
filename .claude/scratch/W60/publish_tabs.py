"""Add the lists chosen from the first anvil tabs to the live guide.

    python .claude/scratch/W60/publish_tabs.py [--go]

In order, stopping at the first failure: the hard items page (new), the data page, Module:PackMule, the guide's parent
page and the three new list pages, then the guide section of Tasks/Blunder Hills.
"""
import json
import os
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
    page = next(iter(g["query"]["pages"].values()))
    return int(page["revisions"][0]["revid"]) if "revisions" in page else 0


hard = open("wiki/Data_Pack_Mule_Hard_Items.wiki", encoding="utf8", newline="").read().replace("\r\n", "\n")
data = open(f"{W}/PackMule.data.final.json", encoding="utf8").read()
module = open(f"{W}/PackMule.final.lua", encoding="utf8", newline="").read().replace("\r\n", "\n")
base = {t: revid(t) for t in ("Data:Pack Mule Hard Items", "Module:PackMule/data.json", "Module:PackMule", "Tasks/Blunder Hills", BASE)}
print(base)
assert base["Data:Pack Mule Hard Items"] == 0
tasks = (w.read("Tasks/Blunder Hills") or "").replace("\r\n", "\n")
start, end = "==Pack Mule Crafter Guide==", "{{#invoke:Tasks|task|world=0|position=5|caption=Stamp Coolection}}"
assert tasks.count(start) == 1 and tasks.count(end) == 1
section = chr(10).join([
    "==Pack Mule Crafter Guide==",
    "The items to craft for each level of the task, and the materials they take, worked out from the game's anvil recipes. "
    f"See [[{BASE}/Fewest Materials|Fewest Materials]] and [[{BASE}/Lowest Level First|Lowest Level First]]; "
    f"[[{BASE}|the guide's page]] has the levels and the lists chosen from the first anvil tabs.",
    "", ""])
new_tasks = tasks[: tasks.index(start)] + section + tasks[tasks.index(end):]
print("Tasks/Blunder Hills", len(tasks), "->", len(new_tasks))
if not GO:
    raise SystemExit
w.edit("Data:Pack Mule Hard Items", hard, "The items the Pack Mule Crafter lists up to tab 2, 3 and 4 are chosen without")
assert (w.read("Data:Pack Mule Hard Items") or "").replace("\r\n", "\n").strip() == hard.strip()
print("hard items saved")
for title, text, summary, model in (
    ("Module:PackMule/data.json", data, "Pack Mule Crafter lists: the lists chosen from the first anvil tabs", ""),
    ("Module:PackMule", module, "Levels table: the smithing level of the lists up to tab 2, 3 and 4", ""),
):
    if revid(title) != base[title]:
        raise SystemExit(f"{title} moved")
    w.edit(title, text, summary, content_model=model)
    saved = w.read(title) or ""
    assert (json.loads(saved) == json.loads(text)) if title.endswith(".json") else saved.replace("\r\n", "\n").strip() == text.strip()
    print("saved", title)
open("wiki/Module_PackMule.lua", "w", encoding="utf8", newline="").write(module)
subprocess.run([sys.executable, f"{W}/guide_pages.py", "PackMule", BASE, "--go"], check=True, env={**os.environ, "PYTHONPATH": "."})
if revid("Tasks/Blunder Hills") != base["Tasks/Blunder Hills"]:
    raise SystemExit("Tasks/Blunder Hills moved")
w.edit("Tasks/Blunder Hills", new_tasks, "Pack Mule Crafter Guide: the lists chosen from the first anvil tabs")
assert (w.read("Tasks/Blunder Hills") or "").replace("\r\n", "\n").strip() == new_tasks.strip()
print("tasks saved")
pages = json.load(open("wiki/_pages.json", encoding="utf8"))
if not any(one["title"] == "Data:Pack Mule Hard Items" for one in pages):
    pages.append({"file": "Data_Pack_Mule_Hard_Items.wiki", "title": "Data:Pack Mule Hard Items"})
    json.dump(pages, open("wiki/_pages.json", "w", encoding="utf8", newline=""), indent=1, ensure_ascii=False)
w.purge(["Tasks/Blunder Hills", BASE] + [f"{BASE}/{n}" for n in ("Up to Tab 2", "Up to Tab 3", "Up to Tab 4")])
