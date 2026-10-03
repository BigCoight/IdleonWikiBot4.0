"""Publishes the table forms: Module:GameTable and its stylesheet from the local
files, Module:Research's board from the local file, and `form = 'table'` on
five tables patched into the live text of their modules. Every page is read
live, its revid guarded, and its saved text written back to wiki/. Without
--go it prints the plan and the subject patches' diffs, and saves nothing."""

import difflib
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT = Path(__file__).resolve().parents[3]
WHOLE = [  # pages whose local file is the new text; refused if live differs from the old local text
    ("Module:GameTable", "wiki/Module_GameTable.lua", "W19: tables take cards or stay tables by content; style= overrides"),
    ("Template:GameTable/styles.css", "wiki/Template_GameTable_styles.css", "W19: the forms' CSS; narrow from 850 px"),
    ("Module:Research", "wiki/Module_Research.lua", "W19: the Research Grid as a board, tiles at the game's coordinates"),
]
PATCHES = [  # (title, local file, [(old, new, count)], summary)
    ("Module:Alchemy", "wiki/Module_Alchemy.lua",
     [("T.draw(frame, { name = 'costs', ", "T.draw(frame, { name = 'costs', form = 'table', ", 2)],
     "W19: the shop cost progressions stay tables"),
    ("Module:Breeding", "wiki/Module_Breeding.lua",
     [("T.draw(frame, { name = 'hearts', ", "T.draw(frame, { name = 'hearts', form = 'table', ", 1)],
     "W19: the hearts progression stays a table"),
    ("Module:JellyOperator", "wiki/Module_JellyOperator.lua",
     [("T.draw(frame, { name = 'tiers', ", "T.draw(frame, { name = 'tiers', form = 'table', ", 1),
      ("T.draw(frame, { name = 'cellLevels', ", "T.draw(frame, { name = 'cellLevels', form = 'table', ", 1)],
     "W19: the tier and cell level progressions stay tables"),
    ("Module:Spelunking", "wiki/Module_Spelunking.lua",
     [("caption = frame.args.caption or 'Levels per Read', ", "form = 'table', caption = frame.args.caption or 'Levels per Read', ", 1)],
     "W19: the levels per read progression stays a table"),
]

go = "--go" in sys.argv
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def committed(path):
    import subprocess
    return subprocess.run(["git", "-C", str(ROOT), "show", f"f0532c6a^:{path}"], capture_output=True, text=True,
                          encoding="utf-8").stdout


planned = []
for title, path, summary in WHOLE:
    base = rev(title)
    live = w.read(title)
    if live.strip() != committed(path).strip():
        raise SystemExit(f"{title} differs from the committed local copy; rebuild on live first")
    planned.append((title, base["revid"], path, (ROOT / path).read_text(encoding="utf-8"), summary))
    print(f"{title}: rev {base['revid']} by {base['user']}; whole page from {path}")
for title, path, edits, summary in PATCHES:
    base = rev(title)
    live = w.read(title)
    text = live
    for old, new, count in edits:
        if text.count(old) != count:
            raise SystemExit(f"{title}: expected {count} of {old!r}, found {text.count(old)}")
        text = text.replace(old, new)
    planned.append((title, base["revid"], path, text, summary))
    print(f"{title}: rev {base['revid']} by {base['user']}")
    for line in difflib.unified_diff(live.splitlines(), text.splitlines(), lineterm="", n=0):
        if not line.startswith(("---", "+++", "@@")):
            print("   ", line[:170])
if not go:
    raise SystemExit("dry run: nothing saved")
for title, base, path, text, summary in planned:
    if rev(title)["revid"] != base:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, text, summary)
    (ROOT / path).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
