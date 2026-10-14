"""Draft every page the publish changes, from its live text, into drafts/ (nothing is sent).

- Module:Bonuses/data.json: the branch's build (wiki-data's output).
- The list calls that gain a stat (Template:Skillingbonus/ subpages, 3D Printer).
- The notes pages: every hand row the trace deletes (hand_rows.json), one TableNote line each.

Each replacement is asserted to occur exactly once. The revid read is kept for the guard.
"""
import json
import pathlib
import re

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.notes import note_calls

HERE = pathlib.Path(__file__).parent
OUT = HERE / "drafts"
OUT.mkdir(exist_ok=True)
w = Wiki(DEFAULT_API)

#: page -> [(old, new)], each old once on the live page.
CALLS = {
    "Template:Skillingbonus/General": [
        ("{{BonusModifiers|title=Skilling Speed (Tool swing speed)|bonuses=Action Frenzy|",
         "{{BonusModifiers|title=Skilling Speed (Tool swing speed)|stat=Mining Speed, Choppin Speed, Fishing Speed, "
         "Catching Speed|bonuses=Action Frenzy|"),
        ("{{BonusModifiers|title=Prowess|bonuses=The OG Skiller (Bonus 1)|",
         "{{BonusModifiers|title=Prowess|stat=Mining Prowess, Choppin Prowess, Fishing Prowess, Catching Prowess|"
         "bonuses=The OG Skiller (Bonus 1)|"),
    ],
    "Template:Skillingbonus/Smithing": [
        ("|title=Crafting|stat=Crafted Item Stats|", "|title=Crafting|stat=Crafted Item Stats, Extra Crafted Stat Chance|"),
    ],
    "Template:Skillingbonus/Trapping": [
        ("|title=Critter Percentage, Utility|stat=Critter Quantity|",
         "|title=Critter Percentage, Utility|stat=Critter Quantity, Remote Trap Collection|"),
    ],
    "Template:Skillingbonus/Construction": [
        ("|title=Cogs|stat=Cog Build Speed|", "|title=Cogs|stat=Cog Build Speed, Cog Inventory Slots|"),
        ("|title=Printer and Samples|stat=Printer Sample Size, Printer Output|",
         "|title=Printer and Samples|stat=Printer Sample Size, Printer Output, Printer Output Multi|"),
        ("|title=Library|stat=Library Checkout Speed, Max Book Level|",
         "|title=Library|stat=Library Checkout Speed, Max Book Level, Minimum Book Level|"),
    ],
    "Template:Skillingbonus/Laboratory": [
        ("|title=Laboratory Line Width|bonuses=", "|title=Laboratory Line Width|stat=Laboratory Connection Range|bonuses="),
    ],
    "Template:Skillingbonus/Cooking": [
        ("|title=Meal Bonuses|bonuses=", "|title=Meal Bonuses|stat=Meal Bonus Multi|bonuses="),
    ],
    "Template:Skillingbonus/Breeding": [
        ("{{BonusModifiers|title=DNA Gains|notes=", "{{BonusModifiers|title=DNA Gains|stat=DNA Gain|notes="),
        ("|title=Breedability & Fenceyard Slots|stat=Breedability Speed|",
         "|title=Breedability & Fenceyard Slots|stat=Breedability Speed, Fenceyard Slots|"),
        ("|title=Egg Cap & Incubator Time|stat=Egg Incubation Time|",
         "|title=Egg Cap & Incubator Time|stat=Egg Incubation Time, Egg Capacity|"),
    ],
    "Template:Skillingbonus/Summoning": [
        ("|title=Bonuses Multipliers|bonuses=", "|title=Bonuses Multipliers|stat=Winner Bonus Multi|bonuses="),
    ],
    "3D Printer": [
        ("{{BonusModifiers|title=Sample Output|stat=Printer Output|bonuses=Wired In, Harriep (Harriep)}}",
         "{{BonusModifiers|title=Sample Output|stat=Printer Output, Printer Output Multi}}"),
    ],
}
#: Before the data: the renamed bonus leaves the 3D Printer call, so the data's render check passes.
FIRST = {"3D Printer": [("|bonuses=Wired In, Harriep (Harriep)}}", "|bonuses=Wired In}}")]}


def revid(title: str) -> dict:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user|timestamp", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def safe(title: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", title)


plan = {}
for stage, edits in (("first", FIRST), ("calls", CALLS)):
    for title, pairs in edits.items():
        base = revid(title)
        live = w.read(title)
        new = live
        for old, rep in pairs:
            assert new.count(old) == 1, (title, old)
            new = new.replace(old, rep, 1)
        (OUT / f"{stage}_{safe(title)}.txt").write_text(new, encoding="utf-8")
        plan[f"{stage}|{title}"] = {"revid": base["revid"], "user": base["user"], "changes": len(pairs)}

rows = json.loads((HERE / "hand_rows.json").read_text(encoding="utf-8"))
for page in sorted({r["page"] for r in rows}):
    gone = {(r["list"], r["row"]) for r in rows if r["page"] == page and r["action"] != "keep"}
    if not gone:
        continue
    base = revid(page)
    live = w.read(page)
    lines = live.split("\n")
    calls = note_calls(live)[0]
    drop = set()
    for call in calls:
        if len(call.args) >= 2 and (call.args[0], call.args[1]) in gone:
            # One TableNote per line on these pages; the line must hold that call alone.
            line = lines[call.line - 1]
            assert line.startswith("{{TableNote|") and line.rstrip().endswith("}}") and line.count("{{TableNote") == 1, line
            drop.add(call.line - 1)
    assert len(drop) == len(gone), (page, len(drop), len(gone))
    new = "\n".join(one for at, one in enumerate(lines) if at not in drop)
    (OUT / f"notes_{safe(page)}.txt").write_text(new, encoding="utf-8")
    plan[f"notes|{page}"] = {"revid": base["revid"], "user": base["user"], "changes": len(drop)}

data = pathlib.Path("generated/exported/1.22/wiki/Bonuses-data.json")
(OUT / "data_Module_Bonuses_data_json.json").write_text(data.read_text(encoding="utf-8"), encoding="utf-8")
plan["data|Module:Bonuses/data.json"] = {**{k: v for k, v in revid("Module:Bonuses/data.json").items()
                                           if k in ("revid", "user")}, "changes": "regenerated"}
(OUT / "plan.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
for key, one in plan.items():
    print(f"{key}: {one['changes']} change(s), last editor {one['user']}, revid {one['revid']}")
