"""Publishes W31's live pages in order, each built on the live text.

    python .claude/scratch/W31/publish.py          plan: revisions, last editors, diffs
    python .claude/scratch/W31/publish.py --go     write, stopping at the first failure

A page is written only when its live text still equals the text `main` holds
for it (so nobody has edited it since the change was drafted) and its revid has
not moved since the plan read it.
"""
import difflib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

GO = "--go" in sys.argv
w = Wiki(DEFAULT_API)
# title, local file, summary: in the order they are written
PAGES = [
    ("Module:TableNotes", "Module_TableNotes.lua", "One Data notice per page: the first call names every notes page and note template"),
    ("Template:TableNotes", "Template_TableNotes.wiki", "Draw the notice through Module:TableNotes so a page shows one"),
    ("Template:GameTable/styles.css", "Template_GameTable_styles.css", "Card options: wide pictures at their own proportions, three cards to a row"),
    ("Module:GameTable", "Module_GameTable.lua", "Card options: across (three to a row) and wide (picture at its own proportions)"),
    ("Module:Caverns", "Module_Caverns.lua", "Bell Actions: pictures drawn whole"),
    ("Module:Arcade", "Module_Arcade.lua", "Gold Ball Shop rotations: three cards to a row"),
    ("Module:Alchemy", "Module_Alchemy.lua", "Bubble chart: the game's level thresholds, 25 to 100,000"),
]


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def norm(text):
    return text.replace("\r\n", "\n").rstrip()


plans = []
for title, file, summary in PAGES:
    base = norm(subprocess.run(["git", "show", f"main:wiki/{file}"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout)
    new = norm((ROOT / "wiki" / file).read_text(encoding="utf-8"))
    now = rev(title)
    live = norm(w.read(title))
    if live != base:
        raise SystemExit(f"{title}: live differs from main's copy (last {now['user']}, rev {now['revid']}); stopped")
    diff = list(difflib.unified_diff(live.splitlines(), new.splitlines(), "live", "new", lineterm="", n=0))
    print(f"{title}: rev {now['revid']}, last {now['user']}, +{sum(1 for d in diff if d.startswith('+') and not d.startswith('+++'))} -{sum(1 for d in diff if d.startswith('-') and not d.startswith('---'))}")
    plans.append((title, new, summary, now["revid"], diff))
if "--diff" in sys.argv:
    for title, _, _, _, diff in plans:
        print("\n=====", title); print("\n".join(diff))
if not GO:
    raise SystemExit("plan only: nothing written")

w.log_in(*upload.credentials(None, None))
for title, new, summary, revid, _ in plans:
    if rev(title)["revid"] != revid:
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, new, summary)
    print("written", title, rev(title)["revid"])
