"""Add a six-to-a-row rule to Template:GameTable/styles.css, built on the live text.

    python .claude/scratch/W60/update_styles.py [--go]
"""
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

TITLE = "Template:GameTable/styles.css"
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def revid() -> int:
    g = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": TITLE, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(g["query"]["pages"].values()))["revisions"][0]["revid"])


base = revid()
live = (w.read(TITLE) or "").replace("\r\n", "\n")
old = "\t.gt-across-5 .gt-head {\n\t\tflex-wrap: wrap;\n\t\trow-gap: 4px;\n\t}\n"
assert live.count(old) == 1
add = (
    "\n\t/* Six to a row (spec.across = 6): cards holding a name and a figure, a list of\n"
    "\t   materials, each at least 180px wide. */\n"
    "\t.gt-across-6 .gt-list {\n"
    "\t\tgrid-template-columns: repeat(auto-fill, minmax(max(180px, calc((100% - 40px) / 6)), 1fr));\n"
    "\t}\n\n"
    "\t.gt-across-6 .gt-head {\n\t\tflex-wrap: wrap;\n\t\trow-gap: 4px;\n\t}\n"
)
new = live.replace(old, old + add, 1)
print(f"revid {base}: {len(live)} -> {len(new)}")
if "--go" in sys.argv:
    if revid() != base:
        raise SystemExit("moved")
    w.edit(TITLE, new, "Cards: a six-to-a-row option")
    saved = (w.read(TITLE) or "").replace("\r\n", "\n")
    assert saved.strip() == new.strip()
    open("wiki/Template_GameTable_styles.css", "w", encoding="utf8", newline="").write(saved)
    print("saved")
