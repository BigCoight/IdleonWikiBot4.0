"""W26 follow-up 2: Module:GameTable reads every row of a table for a blank
first cell (a row continuing the one above: a grouped table, kept a table),
the first 12 for the name's form. Alchemy gift's last row is the case.

    python .claude/scratch/W26/followup2.py          plan and diff
    python .claude/scratch/W26/followup2.py --go     write
"""

import difflib
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

GO = "--go" in sys.argv
SUMMARY = "W26: a table whose first cell is blank on any row stays a table"
CHANGES = [
    ("""    local seen = 0
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local s = shownText(row.cells[title])
            -- A row with no name of its own continues the one above: a grouped table.
            if s == '' then return false end
            do""",
     """    -- Every row is read for a blank name (a row continuing the one above: a
    -- grouped table); the first 12 for the name's form.
    local seen = 0
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local s = shownText(row.cells[title])
            if s == '' then return false end
            if seen < 12 then"""),
    ("""                seen = seen + 1
                if seen == 12 then break end""",
     """                seen = seen + 1"""),
]

w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


title, base, local = "Module:GameTable", 100358, "Module_GameTable.lua"
now = rev(title)
if now["revid"] != base or now["user"] != "BigCoight":
    raise SystemExit(f"{title} is at {now}, not {base}; nothing written")
text = w.read(title)
new = text
for old, rep in CHANGES:
    if new.count(old) != 1:
        raise SystemExit(f"expected one occurrence of: {old}")
    new = new.replace(old, rep, 1)
print(chr(10).join(difflib.unified_diff(text.splitlines(), new.splitlines(), "live", "new", lineterm="", n=2)))
if not GO:
    raise SystemExit("dry run: nothing written")
w.log_in(*upload.credentials(None, None))
if rev(title)["revid"] != base:
    raise SystemExit(f"{title} moved; nothing written")
w.edit(title, new, SUMMARY)
(ROOT / "wiki" / local).write_text(w.read(title), encoding="utf-8", newline=chr(10))
print("written", title, rev(title)["revid"])
