"""The number cards' caption on one line on a phone: a patch to the Table
Looks CSS, built on the live text and guarded by revid."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

TITLE = "User:BigCoight/sandbox/Table Looks/styles.css"
OLD = "\t.gtl-ncards tr.gtl-headrow {\n\t\tdisplay: none;\n\t}\n"
NEW = OLD + "\n\ttable.gtl-ncards > caption {\n\t\tdisplay: block;\n\t\tmax-width: none;\n\t\tposition: static;\n\t\ttext-align: center;\n\t}\n"

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev():
    got = w._call({"action": "query", "prop": "revisions", "titles": TITLE, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


if rev()["revid"] != 99647:
    raise SystemExit(f"{TITLE} edited since 99647: {rev()}")
live = w.read(TITLE)
assert live.count(OLD) == 1
text = live.replace(OLD, NEW, 1)
if rev()["revid"] != 99647:
    raise SystemExit(f"{TITLE} moved")
w.edit(TITLE, text, "W19: number cards' caption on one line on a phone")
(Path(__file__).parent / "table_looks.css").write_text(w.read(TITLE), encoding="utf-8", newline="\n")
print("saved", rev()["revid"])
for page in ("Upgrade List", "Numbers Table", "Board"):
    w._call({"action": "purge", "titles": f"User:BigCoight/sandbox/Table Looks/{page}"}, post=True)
