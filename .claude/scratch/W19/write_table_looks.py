"""Writes the W19 Table Looks sandbox and updates the Phone Rule sandbox.
New pages are refused if they exist; existing ones are patched on the live
text and guarded by revid."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
BASE = "User:BigCoight/sandbox/Table Looks"
NEW = [
    ("Module:GameTable/sandbox", "Module_GameTable_sandbox.lua", "", "W19: candidate looks for Module:GameTable, sandbox"),
    (f"{BASE}/styles.css", "table_looks.css", "sanitized-css", "W19: CSS for the candidate table looks"),
    (f"{BASE}/Upgrade List", "page_upgrade.wiki", "", "W19: upgrade list looks"),
    (f"{BASE}/Numbers Table", "page_numbers.wiki", "", "W19: numbers table looks"),
    (f"{BASE}/Board", "page_board.wiki", "", "W19: board looks"),
]
CAPTION = """	table.wikitable > caption {
		position: sticky;
		left: 0;
		max-width: calc(100vw - 32px);
		text-align: left;
	}

	table.wikitable th,
	table.wikitable td {"""

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values())).get("revisions", [None])[0]


for title, *_ in NEW:
    if w.read(title) is not None:
        raise SystemExit(f"{title} exists; nothing written")

patches = [
    ("User:BigCoight/sandbox/Phone Rule/styles.css", "\ttable.wikitable th,\n\ttable.wikitable td {", CAPTION),
    ("User:BigCoight/sandbox/Phone Rule", "== Meals (20 columns) ==", "== Meals (3 columns, long text) =="),
]
planned = []
for title, old, new in patches:
    base = rev(title)
    if base["user"] != "BigCoight" or base["revid"] not in (99569, 99570):
        raise SystemExit(f"{title} edited since: {base}")
    live = w.read(title)
    assert live.count(old) == 1, title
    planned.append((title, base["revid"], live.replace(old, new, 1)))

for title, source, model, summary in NEW:
    w.edit(title, (HERE / source).read_text(encoding="utf-8"), summary, content_model=model)
    print("created", title, rev(title)["revid"])
for title, base, text in planned:
    if rev(title)["revid"] != base:
        raise SystemExit(f"{title} moved")
    w.edit(title, text, "W19: caption stays in view; heading corrected")
    print("updated", title, rev(title)["revid"])
