"""T4 cards at every width, and cards of one height per row (A): three
patches built on the live text, each guarded by its revid."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
BASE = "User:BigCoight/sandbox/Table Looks"
PATCHES = [
    ("Module:GameTable/sandbox", 99571, "Module_GameTable_sandbox.lua", [
        ("    U2 = function(frame, spec) return entries(frame, spec, 'cards') end,",
         "    T4 = function(frame, spec) return entries(frame, spec, 'pairs') end,\n"
         "    U2 = function(frame, spec) return entries(frame, spec, 'cards') end,"),
        ("--            phone, U2 card per row,",
         "--            phone, T4 card per row with label and value lines, U2 card per row,"),
    ], "W19: T4, a card per row at every width"),
    (f"{BASE}/Numbers Table", 99574, "page_numbers.wiki", [
        ("== A wide table: today ==",
         "== T4: a card per row at every width ==\n"
         "{{#invoke:GameTable/sandbox|preview|module=Alchemy|fn=vialLevels|style=T4|caption=Vials by Level}}\n\n"
         "== A wide table: today =="),
    ], "W19: T4 section"),
    (f"{BASE}/styles.css", 99578, "table_looks.css", [
        ("\tgrid-template-columns: repeat(auto-fill, minmax(250px, 1fr));\n\talign-items: start;",
         "\tgrid-template-columns: repeat(auto-fill, minmax(250px, 1fr));\n\talign-items: stretch;"),
        (".gtl-card {\n\tmin-width: 0;", ".gtl-card {\n\tdisplay: flex;\n\tflex-direction: column;\n\tmin-width: 0;"),
        ("\tgap: 6px;\n\tmargin-top: 6px;\n\tfont-size: 0.85em;",
         "\tgap: 6px;\n\tmargin-top: auto;\n\tpadding-top: 6px;\n\tfont-size: 0.85em;"),
        (".gtl-fields {\n\tmargin-top: 6px;\n}", ".gtl-fields {\n\tmargin-top: auto;\n\tpadding-top: 6px;\n}"),
    ], "W19: cards of one height per row, fields at the bottom"),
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
