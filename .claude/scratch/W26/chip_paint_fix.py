"""Chips drawn in solid colours and labels drawn opaque, so a page of cards
scrolls smoothly on a desktop. Template:GameTable/styles.css, built on the
live text at rev 100382.

Measured in the browser pane at 1440 px, the page scrolled top to bottom
with a frame timer (W26 decision 11): Fisticuffs' median frame 16.7-25 ms
live, 4.2 ms with this change, 4.2 ms with no bot tables at all; Smithing
Anvil Tab 2 16.7 ms live, 8.4 ms with it. The cost is translucent pills
(rgba background and border on rounded corners) and labels drawn at
opacity 0.75, hundreds of each on screen at once. At 375 px every variant
scrolled at 4.2 ms.

    python .claude/scratch/W26/chip_paint_fix.py          plan and diff
    python .claude/scratch/W26/chip_paint_fix.py --go     write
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
BASE = 100382
NL = chr(10)
CHIP_OLD = NL.join(["\tborder: 1px solid rgba(128, 128, 128, 0.45);", "\tborder-radius: 12px;",
                    "\tbackground: rgba(128, 128, 128, 0.12);"])
CHIP_NEW = NL.join(["\tborder: 1px solid var(--contrast-3);", "\tborder-radius: 3px;",
                    "\tbackground-color: var(--base-1);"])
LABEL_OPACITY = "opacity: 0.75;"

w = Wiki(DEFAULT_API)


def rev():
    got = w._call({"action": "query", "prop": "revisions", "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


now = rev()
if now["revid"] != BASE or now["user"] != "BigCoight":
    raise SystemExit(f"{TITLE} is at {now}, not {BASE}; nothing written")
live = w.read(TITLE)
if live.count(CHIP_OLD) != 1:
    raise SystemExit("the chip's translucent border and background are not where expected; nothing written")
new = live.replace(CHIP_OLD, CHIP_NEW, 1)
lines = new.split(NL)
kept = [line for line in lines if line.strip() != LABEL_OPACITY]
if len(lines) - len(kept) != 4:
    raise SystemExit(f"expected 4 label opacities, found {len(lines) - len(kept)}; nothing written")
new = NL.join(kept)
print(NL.join(difflib.unified_diff(live.split(NL), new.split(NL), "live", "new", lineterm="", n=2)))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
if rev()["revid"] != BASE:
    raise SystemExit(f"{TITLE} moved; nothing written")
w.edit(TITLE, new, "W26: solid chips and opaque labels (translucent pills slowed desktop scrolling)",
       content_model="sanitized-css")
(ROOT / "wiki" / "Template_GameTable_styles.css").write_text(w.read(TITLE), encoding="utf-8", newline=NL)
print("written", TITLE, rev()["revid"])
