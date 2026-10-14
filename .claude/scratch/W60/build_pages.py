"""Build the new text of every page of this change from the live text, write it to a directory and
print each page's diff. Reads the wiki; writes nothing to it.

    python .claude/scratch/W60/build_pages.py <scratch dir holding live_*.txt, PetMart.draft.lua, guide.wiki> <out dir>

Every replacement asserts its target occurs once. A data page is the live JSON with only the
intended tables replaced; the wiki re-lays JSON out on save, so pages are compared parsed.
"""

from __future__ import annotations

import difflib
import json
import sys

SP, OUT = sys.argv[1], sys.argv[2]


def read(name: str) -> str:
    return open(f"{SP}/{name}", encoding="utf8", newline="").read().replace("\r\n", "\n")


def write(name: str, text: str) -> None:
    open(f"{OUT}/{name}", "w", encoding="utf8", newline="").write(text)


def show(title: str, old: str, new: str) -> None:
    diff = list(difflib.unified_diff(old.splitlines(), new.splitlines(), "live", "new", lineterm="", n=1))
    print(f"\n##### {title}: {len(old)} -> {len(new)} bytes, {sum(1 for d in diff if d[:1] in '+-' and d[:3] not in ('+++', '---'))} changed lines")
    print("\n".join(diff[:80]))
    if len(diff) > 80:
        print(f"... {len(diff) - 80} more diff lines")


# -- data pages: the live tables, with only the intended ones replaced ----------------------------
sneak_live = json.loads(read("live_Module_Sneaking_data.json.txt"))
sneak_new = json.load(open("generated/exported/1.22/wiki/Sneaking-data.json", encoding="utf8"))
patched = json.loads(json.dumps(sneak_live))
patched["_tables"]["upgrades"] = sneak_new["_tables"]["upgrades"]
assert {k for k in patched["_tables"]} == {k for k in sneak_live["_tables"]}
write("Module_Sneaking_data.json", json.dumps(patched, indent="\t", ensure_ascii=False))
pet_live = json.loads(read("live_Module_PetMart_data.json.txt"))
pet_new = json.load(open("generated/exported/1.22/wiki/PetMart-data.json", encoding="utf8"))
patched_pet = json.loads(json.dumps(pet_live))
patched_pet["_tables"]["bundles"] = pet_new["_tables"]["bundles"]
write("Module_PetMart_data.json", json.dumps(patched_pet, indent="\t", ensure_ascii=False))
for title, a, b in (("Module:Sneaking/data.json", sneak_live, patched), ("Module:PetMart/data.json", pet_live, patched_pet)):
    changed = [k for k in b["_tables"] if a["_tables"].get(k) != b["_tables"][k]]
    print(f"\n##### {title}: tables changed or added: {changed}")
    if "upgrades" in changed:
        for x, y in zip(a["_tables"]["upgrades"]["rows"], b["_tables"]["upgrades"]["rows"]):
            d = {k: (x.get(k), y.get(k)) for k in set(x) | set(y) if x.get(k) != y.get(k) and k in ("costFormula",)}
            if d:
                print("  ", x["name"], d["costFormula"][0], "->", d["costFormula"][1])

# -- modules ------------------------------------------------------------------------------------------
sneak_module = read("live_Module_Sneaking.txt")
draft = open(".claude/scratch/W60/Module_Sneaking.draft.lua", encoding="utf8", newline="").read().replace("\r\n", "\n")
write("Module_Sneaking.lua", draft)
show("Module:Sneaking", sneak_module, draft)
pet_module = read("live_Module_PetMart.txt")
pet_draft = read("PetMart.draft.lua")
write("Module_PetMart.lua", pet_draft)
show("Module:PetMart", pet_module, pet_draft)

# -- articles -------------------------------------------------------------------------------------------
gem = read("live_Gem Shop.txt")
anchor = "==Cosmetics=="
assert gem.count(anchor) == 1
section = (
    "===Pet Mart Bundles===\n"
    "The [[Pet Mart]]'s bundle panel offers one of these at a time, in this order, skipping a bundle whose pet "
    "the account owns or whose pack it has bought.\n"
    "{{#invoke:PetMart|bundles}}\n\n"
)
new_gem = gem.replace(anchor, section + anchor, 1)
write("Gem_Shop.wiki", new_gem)
show("Gem Shop", gem, new_gem)
tasks = read("live_Tasks_Blunder Hills.txt")
mule = "{{#invoke:Tasks|task|world=0|position=4|caption=Pack Mule Crafter}}\n"
assert tasks.count(mule) == 1
guide = read("guide.wiki").rstrip("\n") + "\n"
new_tasks = tasks.replace(mule, mule + "\n" + guide, 1)
write("Tasks_Blunder_Hills.wiki", new_tasks)
show("Tasks/Blunder Hills", tasks, new_tasks.replace(guide, "[... Pack Mule Crafter Guide: %d lines ...]\n" % guide.count("\n")))
