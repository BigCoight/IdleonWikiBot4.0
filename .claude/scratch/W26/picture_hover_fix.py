"""No square behind a card's picture and no hover tint: a picture overflowing
the purple square read badly, and nothing on a card is clickable (the
maintainer, 2026-10-04). Template:GameTable/styles.css, built on the live
text at rev 100471. The picture keeps its box, so names still line up.

    python .claude/scratch/W26/picture_hover_fix.py          plan and diff
    python .claude/scratch/W26/picture_hover_fix.py --go     write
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
BASE = 100471
NL = chr(10)
CHANGES = [
    (NL.join([".gt-item:hover {", "\tbackground-image: linear-gradient(var(--accent-3), var(--accent-3));", "}", "", ""]), ""),
    (NL.join(["\tjustify-content: center;", "\tborder-radius: 3px;", "\tbackground-color: var(--accent-2);", "}"]),
     NL.join(["\tjustify-content: center;", "}"])),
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
        raise SystemExit(f"expected one of {old!r}, found {new.count(old)}; nothing written")
    new = new.replace(old, rep, 1)
print(NL.join(difflib.unified_diff(live.split(NL), new.split(NL), "live", "new", lineterm="", n=2)))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
if rev()["revid"] != BASE:
    raise SystemExit(f"{TITLE} moved; nothing written")
w.edit(TITLE, new, "W26: no square behind card pictures; no hover tint (cards are not clickable)",
       content_model="sanitized-css")
(ROOT / "wiki" / "Template_GameTable_styles.css").write_text(w.read(TITLE), encoding="utf-8", newline=NL)
print("written", TITLE, rev()["revid"])
