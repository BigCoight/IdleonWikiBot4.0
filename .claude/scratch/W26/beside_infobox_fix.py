"""Cards sit beside a page's infobox (the maintainer, 2026-10-04): the card
list no longer clears floats, which pushed it below a floating infobox
(Equinox Broadbass' drop table started under the box, a column of empty
space beside it). The [Collapse] toggle, which floated and narrowed the
grid beside it, is pinned to the top right corner of the card block
instead. Template:GameTable/styles.css, built on the live text at rev 100528.

Measured in the pane at 1440 px with the CSS injected: Equinox Broadbass'
drop table starts beside the infobox (2 columns, y 491) instead of below it
(3 columns, y 986); Laboratory's folding lists keep 3 columns at 876 px with
the toggle over no card (dropping the clear alone gave 2 columns, 774 px).

    python .claude/scratch/W26/beside_infobox_fix.py          plan and diff
    python .claude/scratch/W26/beside_infobox_fix.py --go     write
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
BASE = 100528
NL = chr(10)
CHANGES = [
    (NL.join([".gt-up {", "\tmargin: 0.5em 0;", "}", "",
              "/* The cards themselves, under the caption: the part that folds. Below the",
              "   [Collapse] toggle, which would otherwise narrow the grid beside it. */",
              ".gt-list {", "\tclear: both;", "\tdisplay: grid;"]),
     NL.join([".gt-up {", "\tposition: relative;", "\tmargin: 0.5em 0;", "}", "",
              "/* The [Collapse] toggle in the block's top right corner, on the caption's",
              "   line: floated, it would narrow the whole grid beside it. The list does",
              "   not clear floats, so cards sit beside a page's infobox. */",
              ".gt-up > .mw-collapsible-toggle {", "\tposition: absolute;", "\ttop: 0;", "\tright: 0;",
              "\tfloat: none;", "}", "",
              ".gt-up > .mw-collapsible-toggle + .gt-list {", "\tmargin-top: 1.6em;", "}", "",
              "/* The cards themselves, under the caption: the part that folds. */",
              ".gt-list {", "\tdisplay: grid;"])),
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
print(NL.join(difflib.unified_diff(live.split(NL), new.split(NL), "live", "new", lineterm="", n=1)))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
if rev()["revid"] != BASE:
    raise SystemExit(f"{TITLE} moved; nothing written")
w.edit(TITLE, new, "W26: cards sit beside a page's infobox; the collapse toggle pinned to the top right",
       content_model="sanitized-css")
(ROOT / "wiki" / "Template_GameTable_styles.css").write_text(w.read(TITLE), encoding="utf-8", newline=NL)
print("written", TITLE, rev()["revid"])
