"""Takes the per-card shadow out of Template:GameTable/styles.css: a blurred
shadow on every card is repainted while a long page scrolls. Cards keep the
Main Page's border, background and corners.

    python .claude/scratch/W26/shadow_fix.py          plan and diff
    python .claude/scratch/W26/shadow_fix.py --go     write

Built on the live text, refused unless the page is at the revid W26 saved
(100331) and was last edited by the bot; the saved text goes back to
wiki/Template_GameTable_styles.css.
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
BASE = 100331
SHADOW = "box-shadow: 0 0 8px rgba(0, 0, 0, 0.15);"

w = Wiki(DEFAULT_API)


def rev():
    got = w._call({"action": "query", "prop": "revisions", "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


now = rev()
if now["revid"] != BASE or now["user"] != "BigCoight":
    raise SystemExit(f"{TITLE} is at {now}, not {BASE}; nothing written")
live = w.read(TITLE)
lines = live.split("\n")
kept = [line for line in lines if line.strip() != SHADOW]
if len(lines) - len(kept) != 4:
    raise SystemExit(f"expected 4 card shadows, found {len(lines) - len(kept)}; nothing written")
new = "\n".join(kept)
print("\n".join(difflib.unified_diff(lines, kept, "live", "new", lineterm="", n=2)))
if "--go" not in sys.argv:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
if rev()["revid"] != BASE:
    raise SystemExit(f"{TITLE} moved; nothing written")
w.edit(TITLE, new, "W26: cards without a per-card shadow (repainted on every scroll); border and background kept",
       content_model="sanitized-css")
(ROOT / "wiki" / "Template_GameTable_styles.css").write_text(w.read(TITLE), encoding="utf-8", newline="\n")
print("written", TITLE, rev()["revid"])
