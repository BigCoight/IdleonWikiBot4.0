"""Publishes the bonus-list rollout: Module:Bonuses and its data, the notes pages,
then the 32 pages whose hand-written bonus tables become {{BonusModifiers}} lists.

The plan is full_plan.json, built by full_plan.py on live.json (the live pages'
texts and revisions when it was read); both sit in the directory given as the
first argument. Dry run without ``--go``: prints every page, what it does and
its guard. With ``--go`` it writes in that order and stops at the first page
whose revision moved since the plan was read, or that exists where it is to be
created. Afterwards it re-parses each page and reports errors and red links.
"""
import json
import pathlib
import re
import sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

here = pathlib.Path(__file__).parent
wt = here.parents[2]
plan_dir = pathlib.Path(sys.argv[1])
plan = json.loads((plan_dir / "full_plan.json").read_text(encoding="utf-8"))
live = json.loads((plan_dir / "live.json").read_text(encoding="utf-8"))
BOT = "BigCoight"
CORAL = "Data:Coral Reef Notes"
SUMMARY_PAGE = "Bonus list drawn from the game's stat formulas, each bonus with its level box"
SUMMARY_NOTES = "What the bonus lists need that the game does not state"

w = Wiki(DEFAULT_API)
steps: list[tuple[str, str, str, str, object]] = []  # title, text, model, summary, guard

for title, path, model in [("Module:Bonuses/data.json", wt / "generated/exported/1.22/wiki/Bonuses-data.json", "json"),
                           ("Module:Bonuses", wt / "wiki/Module_Bonuses.lua", "")]:
    rev = w.revisions([title])[title]
    steps.append((title, path.read_text(encoding="utf-8"), model,
                  "Bonus lists: rows found at their place in the game's tables, the Lamp's wishes and the "
                  "Sneaking charms" if model == "json" else "Bonus lists: each mark filled from its own curve "
                  "where a row has one for each", rev.revid))

for title, text in plan["notes_texts"].items():
    steps.append((title, text, "", SUMMARY_NOTES, "absent"))
coral = w.read(CORAL)
coral_rev = w.revisions([CORAL])[CORAL]
lines = plan["notes"].get(CORAL, [])
if lines:
    end = coral.rstrip().rfind("|}")
    assert end > 0 and coral.rstrip().endswith("|}"), "the Coral Reef notes table does not end the page"
    new_coral = coral.rstrip()[:end] + "\n".join(lines) + "\n|}\n"
    steps.append((CORAL, new_coral, "", SUMMARY_NOTES, coral_rev.revid))

revs = live["revs"]
for title, text in plan["pages"].items():
    held = revs.get(title)
    revid = held.get("revid") if isinstance(held, dict) else None
    steps.append((title, text, "", SUMMARY_PAGE, ("text", revid, live["texts"][title])))

stop = []
for title, text, model, summary, guard in steps:
    rev = w.revisions([title])[title]
    if guard == "absent":
        note = "create" if rev is None else f"EXISTS (rev {rev.revid} by {rev.user})"
        if rev is not None:
            stop.append(f"{title} exists")
    elif isinstance(guard, tuple):
        _, revid, old = guard
        same = (w.read(title) or "").strip() == old.strip()
        note = f"rev {rev.revid if rev else None} {'= plan' if same else 'MOVED since the plan'}"
        if not same:
            stop.append(f"{title} moved since the plan")
    else:
        note = f"rev {rev.revid} (guard {guard}) by {rev.user}"
        if rev.revid != guard:
            stop.append(f"{title} moved")
    print(f"{title:50} {len(text):8} {note}")
if stop:
    sys.exit("stopping:\n" + "\n".join(stop))
print(len(steps), "writes")
if "--go" not in sys.argv:
    sys.exit("dry run: nothing written")

w.log_in(*upload.credentials(None, None))
for title, text, model, summary, guard in steps:
    rev = w.revisions([title])[title]
    if guard == "absent":
        if rev is not None:
            sys.exit(f"{title} appeared; stopping before it")
    elif isinstance(guard, tuple):
        if (w.read(title) or "").strip() != guard[2].strip():
            sys.exit(f"{title} moved; stopping before it")
    elif rev.revid != guard:
        sys.exit(f"{title} moved; stopping before it")
    w.edit(title, text, summary, content_model=model)
    print("saved", title, w.revisions([title])[title].revid)
(wt / "wiki/Module_Bonuses.lua").write_text(w.read("Module:Bonuses"), encoding="utf-8")

print("purged", w.purge(list(plan["pages"])))
for title in plan["pages"]:
    html = w._call({"action": "parse", "format": "json", "formatversion": "2", "page": title, "prop": "text",
                    "disablelimitreport": "1"}, post=True)["parse"]["text"]
    print(f"{title:50} errors {len(re.findall(r'class=\"(?:error|scribunto-error)', html)):2} "
          f"red {len(re.findall(r'class=\"new\"', html)):3} fills {html.count('class=\"gt-per'):4} "
          f"boxes {html.count('gtc-field'):4}")
