"""Chips and list fields with no data are not drawn; the phone layout starts
at 850 px. Three patches on the live text, each guarded by its revid."""

from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
LIST_OLD = r"""                for _, field in ipairs(fields) do
                    parts[#parts + 1] = '<span class="gtl-meta-item"><span class="gtl-label">' .. field.head ..
                        '</span> <span class="gtl-value">' .. field.cell .. '</span></span>'
                end"""
LIST_NEW = r"""                for _, field in ipairs(fields) do
                    if not blank(field.cell) then
                        parts[#parts + 1] = '<span class="gtl-meta-item"><span class="gtl-label">' .. field.head ..
                            '</span> <span class="gtl-value">' .. field.cell .. '</span></span>'
                    end
                end"""
CHIP_OLD = r"""                    if kind == 'cards' then
                        parts[#parts + 1] = '<span class="gtl-chip"><span class="gtl-label">' .. field.head ..
                            '</span><span class="gtl-value">' .. field.cell .. '</span></span>'
                    else"""
CHIP_NEW = r"""                    if kind == 'cards' then
                        if not blank(field.cell) then
                            parts[#parts + 1] = '<span class="gtl-chip"><span class="gtl-label">' .. field.head ..
                                '</span><span class="gtl-value">' .. field.cell .. '</span></span>'
                        end
                    else"""
HELPER_OLD = "local function entries(frame, spec, kind)"
HELPER_NEW = """-- A field with no data: empty, or only a dash. A chip or list field is not
-- drawn for it; a card's label and value lines (T3, T4) keep it as a dash.
local function blank(cell)
    local s = plain(cell)
    return s == '' or s == '—'
end

local function entries(frame, spec, kind)"""
PATCHES = [
    ("Module:GameTable/sandbox", 99584, "Module_GameTable_sandbox.lua",
     [(LIST_OLD, LIST_NEW), (CHIP_OLD, CHIP_NEW), (HELPER_OLD, HELPER_NEW)],
     "W19: no chip or list field for a value with no data"),
    ("User:BigCoight/sandbox/Table Looks/styles.css", 99585, "table_looks.css",
     [("@media screen and (max-width: 720px)", "@media screen and (max-width: 850px)", 3)],
     "W19: phone layout from 850 px, the wiki's own breakpoint"),
    ("User:BigCoight/sandbox/Phone Rule/styles.css", 99576, "phone_rule.css",
     [("@media screen and (max-width: 720px)", "@media screen and (max-width: 850px)", 1)],
     "W19: phone rule from 850 px, the wiki's own breakpoint"),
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
    for edit in edits:
        old, new, count = (*edit, 1) if len(edit) == 2 else edit
        assert text.count(old) == count, (title, old[:60], text.count(old))
        text = text.replace(old, new)
    planned.append((title, expected, local, text, summary))
for title, expected, local, text, summary in planned:
    if rev(title)["revid"] != expected:
        raise SystemExit(f"{title} moved")
    w.edit(title, text, summary)
    (HERE / local).write_text(w.read(title), encoding="utf-8", newline="\n")
    print("saved", title, rev(title)["revid"])
for page in ("Table Looks/Upgrade List", "Table Looks/Numbers Table", "Table Looks/Board", "Phone Rule"):
    w._call({"action": "purge", "titles": f"User:BigCoight/sandbox/{page}"}, post=True)
