"""Publishes the charm curve kind, the shared totals and the two article edits.

Each module and the gadget must still be, live, the text this branch last
synced from the wiki (the commit named in BASES); each data page must still be
the revision read at the dry run; each article must still hold the line it
changes. Dry run without ``--go``; with it, writes in order, stops at the first
failure, syncs the local copies and re-parses the pages.
"""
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
GADGET = "MediaWiki:Gadget-GameCalculator.js"
#: The commit whose copy of each page is the live text this publish builds on.
BASES = {"Module:PerLevel": ("ce2f97e1", "wiki/Module_PerLevel.lua"),
         "Module:Sneaking": ("ce2f97e1", "wiki/Module_Sneaking.lua"),
         GADGET: ("ce2f97e1", ".claude/context/state/mediawiki/Gadget-GameCalculator.js")}
SNEAKING_OLD = "Note: Max gem values are displayed before multipliers are applied."
SNEAKING_NEW = "Note: gem values are shown before multipliers are applied."
SHRINE = "Primordial Shrine"


def norm(text: str | None) -> str:
    return (text or "").replace("\r\n", "\n").strip()


def at(commit: str, path: str) -> str:
    return subprocess.run(["git", "show", f"{commit}:{path}"], capture_output=True, text=True,
                          encoding="utf-8", cwd=wt).stdout


sys.path.insert(0, str(here))
import build_gadget  # noqa: E402

w = Wiki(DEFAULT_API)
steps = []  # title, text, model, summary, check
steps.append(("Module:PerLevel", (wt / "wiki/Module_PerLevel.lua").read_text(encoding="utf-8"), "",
              "Per-level notation: a Sneaking charm's stat by its level", "base"))
steps.append((GADGET, build_gadget.build(), "javascript", "Per-level fills: a Sneaking charm's stat", "base"))
for name, summary in [("Sneaking", "Each charm's stat by its level"), ("Bonuses", "Bonus lists: the totals a "
                      "stat's function shares between its branches, and the Sneaking charms by level")]:
    title = f"Module:{name}/data.json"
    steps.append((title, (exported / f"{name}-data.json").read_text(encoding="utf-8"), "json", summary,
                  w.revisions([title])[title].revid))
steps.append(("Module:Sneaking", (wt / "wiki/Module_Sneaking.lua").read_text(encoding="utf-8"), "",
              "Each charm's stat by its level, with a level box", "base"))
sneaking = w.read("Sneaking")
steps.append(("Sneaking", sneaking.replace(SNEAKING_OLD, SNEAKING_NEW), "",
              "The gem table draws every gem count, not only the maximum", SNEAKING_OLD))
shrine = w.read(SHRINE)
found = re.findall(r"\|shrinebonus=[^|]*\|", shrine)
steps.append((SHRINE, shrine.replace(found[0], "|shrinebonus={{#invoke:Bonuses|bonus|name=" + SHRINE + "}}|")
              if len(found) == 1 else shrine, "", "The shrine's bonus as the game writes it, with a level box",
              found[0] if len(found) == 1 else "MISSING"))

stop = []
for title, text, model, summary, check in steps:
    live = w.read(title)
    rev = w.revisions([title])[title]
    if check == "base":
        commit, path = BASES[title]
        ok = norm(live) == norm(at(commit, path))
    elif isinstance(check, int):
        ok = rev.revid == check
    else:
        ok = check != "MISSING" and live.count(check) == 1
    print(f"{title:45} rev {rev.revid} by {rev.user:10} {'ok' if ok else 'MOVED'}  {len(text)} chars")
    if not ok:
        stop.append(title)
if stop:
    sys.exit("stopping: " + ", ".join(stop))
if "--go" not in sys.argv:
    sys.exit("dry run: nothing written")

w.log_in(*upload.credentials(None, None))
for title, text, model, summary, check in steps:
    live = w.read(title)
    if check == "base":
        commit, path = BASES[title]
        if norm(live) != norm(at(commit, path)):
            sys.exit(f"{title} moved; stopping before it")
    elif isinstance(check, int):
        if w.revisions([title])[title].revid != check:
            sys.exit(f"{title} moved; stopping before it")
    elif live.count(check) != 1:
        sys.exit(f"{title} moved; stopping before it")
    w.edit(title, text, summary, content_model=model)
    print("saved", title, w.revisions([title])[title].revid)
for title, path in [("Module:PerLevel", "wiki/Module_PerLevel.lua"), ("Module:Sneaking", "wiki/Module_Sneaking.lua")]:
    (wt / path).write_text(w.read(title), encoding="utf-8")
(wt / ".claude/context/state/mediawiki/Gadget-GameCalculator.js").write_bytes(w.read(GADGET).encode("utf-8"))
pages = ["Sneaking", SHRINE, "Construction", "Template:Skillingbonus/Sneaking", "Template:Skillingbonus/Mining",
         "Template:Skillingbonus/General"]
print("purged", w.purge(pages))
for title in pages:
    html = w._call({"action": "parse", "format": "json", "formatversion": "2", "page": title, "prop": "text",
                    "disablelimitreport": "1"}, post=True)["parse"]["text"]
    print(f"{title:40} errors {len(re.findall(r'class=\"(?:error|scribunto-error)', html)):2} "
          f"red {len(re.findall(r'class=\"new\"', html)):3} fills {html.count('class=\"gt-per'):4} "
          f"boxes {html.count('gtc-field'):4}")
