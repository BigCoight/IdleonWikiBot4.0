"""The single-markup forms: the sandbox module and its CSS replaced, the two
pages' calls updated. Each page is the bot's own; refused if anyone else
edited it or it moved."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
BASE = "User:BigCoight/sandbox/Table Looks"
PAGES = [
    # Module and CSS saved first as 99646 and 99647; a database error stopped the run before these two.
    (f"{BASE}/Upgrade List", 99607, "page_upgrade.wiki", "W19: the form by the rule"),
    (f"{BASE}/Numbers Table", 99610, "page_numbers.wiki", "W19: the form by the rule"),
]

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


for title, expected, _, _ in PAGES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} edited since {expected}: {rev(title)}")
for title, expected, local, summary in PAGES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved")
    w.edit(title, (HERE / local).read_text(encoding="utf-8"), summary)
    (HERE / local).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
for page in ("Upgrade List", "Numbers Table", "Board"):
    w._call({"action": "purge", "titles": f"{BASE}/{page}"}, post=True)
