"""Card content at the top with the spare height below, and a dash kept as a
value so cards list the same lines: two patches on the live text, each
guarded by its revid."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
PATCHES = [
    ("User:BigCoight/sandbox/Table Looks/styles.css", 99581, "table_looks.css", [
        ("\tgap: 6px;\n\tmargin-top: auto;\n\tpadding-top: 6px;\n\tfont-size: 0.85em;",
         "\tgap: 6px;\n\tmargin-top: 6px;\n\tfont-size: 0.85em;"),
        (".gtl-fields {\n\tmargin-top: auto;\n\tpadding-top: 6px;\n}", ".gtl-fields {\n\tmargin-top: 6px;\n}"),
    ], "W19: card content at the top, spare height below"),
    ("Module:GameTable/sandbox", 99579, "Module_GameTable_sandbox.lua", [
        ("    local s = tostring(cell or '')\n    s = s:gsub('%[%[File:",
         "    local s = tostring(cell or '')\n    s = s:gsub('&mdash;', '—')\n    s = s:gsub('%[%[File:"),
    ], "W19: a dash is a value, so cards list the same lines"),
]

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


planned = []
for title, expected, local, edits, summary in PATCHES:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} edited since {expected}: {rev(title)}")
    text = w.read(title)
    for old, new in edits:
        assert text.count(old) == 1, (title, old)
        text = text.replace(old, new, 1)
    planned.append((title, expected, local, text, summary))
for title, expected, local, text, summary in planned:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved")
    w.edit(title, text, summary)
    (HERE / local).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
for page in ("Upgrade List", "Numbers Table", "Board"):
    w._call({"action": "purge", "titles": f"User:BigCoight/sandbox/Table Looks/{page}"}, post=True)
