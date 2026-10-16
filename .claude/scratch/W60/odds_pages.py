"""Build the Tournament module draft (live text + the odds layout) and data (live + the odds table) and test the draft.

    python .claude/scratch/W60/odds_pages.py <scratch dir>
"""
import glob
import json
import os
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

SP = sys.argv[1]
w = Wiki(DEFAULT_API)
live = (w.read("Module:Tournament") or "").replace("\r\n", "\n")
new = open(os.path.join(SP, "Tournament.new.lua"), encoding="utf8", newline="").read().replace("\r\n", "\n")
a = new.index("layout.odds = {")
b = new.index("\n}\n", a) + 3
block = new[a:b].rstrip() + "\n\n"
anchor = "local module = T.subject('Tournament', layout)"
assert live.count(anchor) == 1
draft = live.replace(anchor, block + anchor, 1)
old = "for _, name in ipairs({ 'loot', 'roster', 'changes' }) do"
assert draft.count(old) == 1
draft = draft.replace(old, "for _, name in ipairs({ 'loot', 'roster', 'odds', 'changes' }) do", 1)
open(os.path.join(SP, "Tournament.draft.lua"), "w", encoding="utf8", newline="").write(draft)
data = json.loads(w.read("Module:Tournament/data.json") or "")
fresh = json.load(open(glob.glob("generated/exported/1.22/wiki/Tournament-data*.json")[0], encoding="utf8"))
data["_tables"]["odds"] = fresh["_tables"]["odds"]
json.dump(data, open(os.path.join(SP, "Tournament.data.json"), "w", encoding="utf8"), ensure_ascii=False)
print(len(live), "->", len(draft), "; tables", list(data["_tables"]))
