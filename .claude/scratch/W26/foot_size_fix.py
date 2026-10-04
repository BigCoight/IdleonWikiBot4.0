"""A card's foot fields at the card's own text size, and their pictures at the
size their module asks, up to 80 px (vials 52 px, their size in the game; the
maintainer, 2026-10-04: vial pictures tiny, foot text small).
Template:GameTable/styles.css, built on the live text at rev 100356.

    python .claude/scratch/W26/foot_size_fix.py          plan and diff
    python .claude/scratch/W26/foot_size_fix.py --go     write
"""

import difflib
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "Template:GameTable/styles.css"
BASE = 100356
NL = chr(10)
CHANGES = [
    ("\tborder-top: 1px solid rgba(128, 128, 128, 0.35);" + NL + "\tfont-size: 0.9em;" + NL + "}",
     "\tborder-top: 1px solid rgba(128, 128, 128, 0.35);" + NL + "}"),
    ("\tmax-height: 1.6em;" + NL, "\tmax-height: 80px;" + NL),
]

w = Wiki(DEFAULT_API)


def rev():
    got = w._call({"action": "query", "prop": "revisions", "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


now = rev()
if now["revid"] != BASE or now["user"] != "BigCoight":
    raise SystemExit(f"{TITLE} is at {now}, not {BASE}; nothing written")
live = w.read(TITLE)
new = live
for old, rep in CHANGES:
    if new.count(old) != 1:
        raise SystemExit(f"expected one occurrence of {old!r}; nothing written")
    new = new.replace(old, rep, 1)
print(NL.join(difflib.unified_diff(live.split(NL), new.split(NL), "live", "new", lineterm="", n=3)))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
if rev()["revid"] != BASE:
    raise SystemExit(f"{TITLE} moved; nothing written")
w.edit(TITLE, new, "W26: foot fields at the card text size; their pictures at their own size, up to 80 px", content_model="sanitized-css")
(ROOT / "wiki" / "Template_GameTable_styles.css").write_text(w.read(TITLE), encoding="utf-8", newline=NL)
print("written", TITLE, rev()["revid"])
