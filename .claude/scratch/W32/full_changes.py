"""Write User:BigCoight/sandbox/Bonus Lists/Changes for the whole set; nothing else."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from full_plan import diff_table, new_notes_page
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
here = pathlib.Path(__file__).parent
fp = json.loads((here / "full_plan.json").read_text(encoding="utf-8"))
w = Wiki(DEFAULT_API)
TITLE = "User:BigCoight/sandbox/Bonus Lists/Changes"
parts = ["The whole set: every page that used Skillingbonus tables, each table now a list drawn from the game's "
         "stat formulas ([[Template:BonusModifiers]]). Rows the game's data does not name are carried word for "
         "word as notes on the notes pages below; rows the game's data names are drawn from it.",
         f"* Pages: {len(fp['pages'])}; lists: {sum(t.count('{{BonusModifiers') for t in fp['pages'].values())}; "
         f"notes: {sum(len(v) for v in fp['notes'].values())}.",
         "* '''[[Data:Coral Reef Notes]] says the bot never writes it.''' Its three rows below are added once, "
         "as a carried seed; say if they should go on another page instead.",
         "== Pages =="]
live = {}
titles = sorted(fp["pages"])
for i in range(0, len(titles), 40):
    live.update(w.read_many(titles[i:i + 40]))
for title in titles:
    parts.append(diff_table(title, live[title] or "", fp["pages"][title]))
parts.append("== Notes pages ==")
for title, text in sorted(fp["notes_texts"].items()):
    parts.append(diff_table(title + " (new page)", "", text))
coral = w.read("Data:Coral Reef Notes")
lines = fp["notes"]["Data:Coral Reef Notes"]
at = coral.rindex("\n|}")
parts.append(diff_table("Data:Coral Reef Notes", coral, coral[:at] + "\n" + "\n".join(lines) + coral[at:]))
text = "\n\n".join(parts)
print(len(text.encode()), "bytes")
if "--go" not in sys.argv:
    sys.exit("dry run")
w.log_in(*upload.credentials(None, None))
rev = w.revisions([TITLE])[TITLE]
if rev and rev.user != "BigCoight":
    sys.exit("last edited by someone else")
w.edit(TITLE, text, "Bonus lists: the whole set, for review")
print("saved", w.revisions([TITLE])[TITLE].revid)
