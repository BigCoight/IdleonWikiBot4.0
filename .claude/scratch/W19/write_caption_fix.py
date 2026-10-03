"""Caption over the cards and no paragraph gap: a patch to the Table Looks
CSS, built on the live text and guarded by revid."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

TITLE = "User:BigCoight/sandbox/Table Looks/styles.css"
OLD = """.gtl-caption {
	font-weight: bold;
	margin: 0.3em 0;
}"""
NEW = """.gtl-caption {
	grid-column: 1 / -1;
	font-weight: bold;
	text-align: center;
	margin: 0.3em 0;
}

/* Text drawn on its own lines gets no paragraph gap. */
.gtl-body p,
.gtl-key-line p {
	margin: 0;
}"""

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev():
    got = w._call({"action": "query", "prop": "revisions", "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


base = rev()
if base["revid"] != 99572:
    raise SystemExit(f"{TITLE} edited since: {base}")
live = w.read(TITLE)
assert live.count(OLD) == 1
text = live.replace(OLD, NEW, 1)
if rev()["revid"] != base["revid"]:
    raise SystemExit(f"{TITLE} moved")
w.edit(TITLE, text, "W19: caption over the cards; no paragraph gap")
print("saved", rev()["revid"])
local = Path(__file__).parent / "table_looks.css"
local.write_text(w.read(TITLE), encoding="utf-8", newline="\n")
