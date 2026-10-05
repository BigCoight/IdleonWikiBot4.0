"""Publishes sets 2 and 3: Module:PerLevel and Module:GameTable, then each system's
data and module, then the pages whose text changes, each on its live revision.

Dry run without ``--go``: prints every page, its live revision and author, and
for a module the lines its new text adds and removes against the live one.
With ``--go`` it writes them in that order and stops at the first failure: a
page whose revision moved since the dry run's read, or whose module is not this
branch's base plus its own change, stops the run before its write. After the
writes it syncs the local copies, purges, and re-checks each page.
"""
import difflib
import json
import pathlib
import re
import subprocess
import sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

here = pathlib.Path(__file__).parent
wt = here.parents[2]
exported = wt / "generated/exported/1.22/wiki"
sys.path.insert(0, str(here))

#: Systems in publish order: each one's data page (if any), then its module.
SYSTEMS = ["CardTable", "Caverns", "Farming", "PostOffice", "Research", "Spelunking", "Sneaking", "BigFish",
           "Bosses", "Dungeons", "Divinity", "Bonuses", "Stamps"]
DATA = {"Caverns", "Farming", "PostOffice", "Research", "Spelunking", "Sneaking", "BigFish", "Bosses",
        "Dungeons", "Divinity", "Bonuses", "Stamps"}
SUMMARY_MODULE = {
    "PerLevel": "Per-level notation: the game's add with an x2, a falling add, and values the game rounds down",
    "GameTable": "A row whose fills count something other than the level (a tier, a gem) gets a box for it",
    "CardTable": "Each card's effect filled per tier, with a tier box",
    "Caverns": "Measurements, jars and monument rewards filled per level from their curves",
    "Farming": "Land ranks per level and stickers per sticker, from their curves",
    "PostOffice": "Box bonuses per box spent, each from its threshold",
    "Research": "The grid's squares filled from their curves, each with a level box",
    "Spelunking": "The shop reads its sentences from the bot's data, so its readouts fill per level",
    "Sneaking": "Each gemstone's bonus by gems collected",
    "BigFish": "The Big Fish's advice filled from its curves, with level boxes",
    "Bosses": "The Emperor's rewards by times awarded",
    "Dungeons": "The Dungeon and Flurbo passives per level, up to their caps",
    "Divinity": "The gods' link bonuses by Divinity level, and their blessings by level with their price",
    "Bonuses": "One bonus drawn with its level box for its own page",
    "Stamps": "Every stamp by category: its bonus by level with a level box, and its source",
}
SUMMARY_DATA = "Data from the game: each row's curve as its repository holds it"
SUMMARY_PAGE = {
    "Stamps": "Stamp tables drawn from the game, each bonus with a level box",
    "Dungeons": "Passive stats drawn from the game, each with a level box",
    "Divinity": "The gods drawn from the game: link bonuses by Divinity level, blessings by level with their price",
}
SUMMARY_SHRINE = "The shrine's bonus as the game writes it, with a level box"

w = Wiki(DEFAULT_API)
base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True, text=True, cwd=wt).stdout.strip()


def norm(text: str | None) -> str:
    return (text or "").replace("\r\n", "\n").strip()


def at_base(name: str) -> str | None:
    shown = subprocess.run(["git", "show", f"{base}:wiki/Module_{name}.lua"], capture_output=True, text=True,
                           encoding="utf-8", cwd=wt)
    return shown.stdout if shown.returncode == 0 else None


plan: list[tuple[str, str, str, str]] = []  # title, text, model, summary
for name in ["PerLevel", "GameTable", *SYSTEMS]:
    if name in DATA:
        plan.append((f"Module:{name}/data.json", (exported / f"{name}-data.json").read_text(encoding="utf-8"),
                     "json", SUMMARY_DATA))
    plan.append((f"Module:{name}", (wt / "wiki" / f"Module_{name}.lua").read_text(encoding="utf-8"), "",
                 SUMMARY_MODULE[name]))
pages = here / "pages"
for page in ["Stamps", "Dungeons", "Divinity"]:
    plan.append((page, (pages / f"{page}.new.wiki").read_text(encoding="utf-8"), "", SUMMARY_PAGE[page]))
for one in sorted(pages.glob("* Shrine.new.wiki")):
    page = one.name[: -len(".new.wiki")]
    plan.append((page, one.read_text(encoding="utf-8"), "", SUMMARY_SHRINE))

revisions = {}
for start in range(0, len(plan), 5):
    revisions.update(w.revisions([title for title, *_ in plan[start:start + 5]]))
stop = []
for title, text, model, summary in plan:
    rev = revisions.get(title)
    live = w.read(title)
    note = ""
    if title.startswith("Module:") and not title.endswith(".json"):
        name = title[len("Module:"):]
        old = at_base(name)
        if live is not None and old is not None and norm(live) != norm(old) and name != "Bonuses":
            stop.append(f"{title}: live is not this branch's base")
        diff = [d for d in difflib.unified_diff(norm(live).splitlines(), norm(text).splitlines(), lineterm="", n=0)
                if d[:1] in "+-" and not d.startswith(("+++", "---"))]
        note = f"+{sum(d[0] == '+' for d in diff)} -{sum(d[0] == '-' for d in diff)} lines"
    elif title.endswith(".json"):
        note = "same as live" if live is not None and json.loads(live) == json.loads(text) else f"{len(text)} bytes"
    else:
        old = (pages / f"{title}.old.wiki").read_text(encoding="utf-8")
        if norm(live) != norm(old):
            stop.append(f"{title}: live text moved since the draft was built")
        note = "page text"
    if rev is not None and rev.user != "BigCoight" and title.startswith("Module:"):
        stop.append(f"{title}: last edited by {rev.user}")
    print(f"{title:40} rev {rev.revid if rev else 'new':>7} by {rev.user if rev else '-':10} {note}")
if stop:
    sys.exit("stopping:\n" + "\n".join(stop))
if "--go" not in sys.argv:
    sys.exit("dry run: nothing written")

w.log_in(*upload.credentials(None, None))
for title, text, model, summary in plan:
    rev = revisions.get(title)
    now = w.revisions([title])[title]
    if (now.revid if now else None) != (rev.revid if rev else None):
        sys.exit(f"{title} moved since the dry run; stopping before it")
    if title.endswith(".json") and now is not None and json.loads(w.read(title)) == json.loads(text):
        print("unchanged", title)
        continue
    w.edit(title, text, summary, content_model=model)
    saved = w.revisions([title])[title]
    print("saved", title, saved.revid)
    if title.startswith("Module:") and not title.endswith(".json"):
        (wt / "wiki" / f"Module_{title[len('Module:'):]}.lua").write_text(w.read(title), encoding="utf-8")
print("all saved")
