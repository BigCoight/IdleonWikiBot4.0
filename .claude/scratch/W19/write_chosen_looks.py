"""Rewrites the three Table Looks pages to the chosen looks. Each page is the
bot's own; refused if anyone else edited it or it moved."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
BASE = "User:BigCoight/sandbox/Table Looks"
PAGES = [("Upgrade List", 99573, "page_upgrade.wiki"), ("Numbers Table", 99580, "page_numbers.wiki"),
         ("Board", 99575, "page_board.wiki")]

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


for name, expected, _ in PAGES:
    if rev(f"{BASE}/{name}")["revid"] != expected:
        raise SystemExit(f"{name} edited since {expected}: {rev(f'{BASE}/{name}')}")
for name, expected, local in PAGES:
    title = f"{BASE}/{name}"
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved")
    w.edit(title, (HERE / local).read_text(encoding="utf-8"), "W19: the chosen looks; earlier options in history")
    print("saved", title, rev(title)["revid"])
