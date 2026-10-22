"""Module:Divinity/data.json: the live page with the godRanks table added, nothing else changed."""
import json

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

w = Wiki(DEFAULT_API)
live_text = w.read("Module:Divinity/data.json")
live = json.loads(live_text)
built = json.load(open("../../../generated/exported/1.23/wiki/Divinity-data.json", encoding="utf-8"))
assert "godRanks" not in live["_tables"]
draft = json.loads(live_text)
draft["_tables"]["godRanks"] = built["_tables"]["godRanks"]
# Guard: only the new table differs.
assert {k: v for k, v in draft["_tables"].items() if k != "godRanks"} == live["_tables"]
assert {k: v for k, v in draft.items() if k != "_tables"} == {k: v for k, v in live.items() if k != "_tables"}
text = json.dumps(draft, ensure_ascii=False, indent="\t")
assert json.loads(text) == draft
open("draft-Module_Divinity_data.json", "w", encoding="utf-8").write(text)
print(len(live_text), "->", len(text), "rows", len(draft["_tables"]["godRanks"]["rows"]))
