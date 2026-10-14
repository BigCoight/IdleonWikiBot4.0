"""Build the Pet Mart module draft (live text + the bundles layout) and the data page (live + the bundles table)."""
import json, sys
SP = sys.argv[1]
live = open(SP + r"\live_Module_PetMart.txt", encoding="utf8", newline="").read().replace("\r\n", "\n")
new_module = open(SP + r"\PetMart.new.lua", encoding="utf8", newline="").read().replace("\r\n", "\n")
a = new_module.index("layout.bundles = {")
b = new_module.index(chr(10) + "}" + chr(10), a) + 3
block = new_module[a:b].rstrip() + "\n\n"
assert live.count("local module = T.subject('PetMart', layout)") == 1
draft = live.replace("local module = T.subject('PetMart', layout)", block + "local module = T.subject('PetMart', layout)", 1)
old_line = "The tables: offer, pool, stats, discounts."
assert draft.count(old_line) == 1
draft = draft.replace(old_line, "The tables: offer, pool, stats, discounts, bundles.", 1)
open(SP + r"\PetMart.draft.lua", "w", encoding="utf8", newline="").write(draft)
data = json.load(open(SP + r"\live_Module_PetMart_data.json.txt", encoding="utf8"))
fresh = json.load(open("generated/exported/1.22/wiki/PetMart-data.json", encoding="utf8"))
data["_tables"]["bundles"] = fresh["_tables"]["bundles"]
json.dump(data, open(SP + r"\PetMart.data.json", "w", encoding="utf8"), ensure_ascii=False)
print(len(draft), list(data["_tables"]))
