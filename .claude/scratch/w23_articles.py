"""W23: the one-off article edits: a {{TableNotes}} line at the top of every article
that reads a bot data page whose notes page exists. Dry run; --go writes.

Each article is edited on its live text: the call is added before everything
else, the revision is re-read immediately before saving, and a page that
already calls TableNotes, is a redirect, or moved since it was read is left
alone and listed. Changelog pages are not touched. A subject whose notes page
the module would link under a different capitalisation (`Data:Gem shop notes`)
is not named: the link would be red.
"""
import json, pathlib, re, sys
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
go = "--go" in sys.argv
w = Wiki(DEFAULT_API)
NOTES = {"Arcade": "Arcade", "Area": "Area", "Bosses": "Boss", "Caverns": "Caverns", "Guilds": "Guilds",
         "Tasks": "Tasks", "UpgradeVault": "Upgrade Vault", "WindWalker": "Wind Walker"}
rest = json.load(open(".claude/scratch/w23_plan.json"))["rest"]
live_notes = {p["title"] for p in w._call({"action": "query", "list": "allpages", "apnamespace": "3000", "aplimit": "500"})["query"]["allpages"]}
for name in set(NOTES.values()):
    assert f"Data:{name} Notes" in live_notes, name
plan = {}
area_only = []
for article, subjects in sorted(rest.items()):
    if article.startswith("Changelog/"):
        continue
    names = list(dict.fromkeys(NOTES[s] for s in subjects if s in NOTES))
    # `Area` is read for the name-and-link tooltip of {{Area}}; a page that reads
    # nothing else has no bot table to carry the notice, so it is listed apart.
    if names == ["Area"]:
        area_only.append(article)
    elif names:
        plan[article] = names
print(len(area_only), "articles read only the Area data and are left out")
print(len(plan), "articles have a notes page for something they read")
live = w.revisions(list(plan))
todo = {}
for a, names in plan.items():
    r = live.get(a)
    if r is None or re.match(r"\s*#redirect", r.text, re.I) or "{{TableNotes" in r.text:
        print("  skipped", a, "(missing, redirect or already has the notice)")
        continue
    todo[a] = (r.revid, "{{TableNotes|" + "|".join(names) + "}}\n" + r.text)
for a in todo: print(f"  {a}  -> {{{{TableNotes|{'|'.join(plan[a])}}}}}")
print(len(todo), "to edit")
json.dump({a: v[0] for a, v in todo.items()}, open(".claude/scratch/w23_articles.json", "w"), indent=1)
if not go: raise SystemExit("dry run")
from idleonwikibot.core.wiki import upload
w.log_in(*upload.credentials(None, None))
for a, (rid, new) in todo.items():
    now = w.revisions([a])[a]
    if now.revid != rid:
        print("  moved, left alone:", a); continue
    w.edit(a, new, "W23: the data notice")
    print("  wrote", a)
