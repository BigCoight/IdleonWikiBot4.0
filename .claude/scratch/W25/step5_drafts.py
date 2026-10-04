"""Draft W25's box on the title's line in a table (the maintainer, 2026-10-04).

A title cell of one line (a name) becomes a flex row: the name, then the box at
the right, so the column widens to hold both and never clips a word. A cell of
several lines (a whole card) gets the box floated right before its text, beside
its first line. Reads the newest live copy in step3/ and writes
Module_GameTable.step5.txt beside it. Nothing is written to the wiki.

    python .claude/scratch/W25/step5_drafts.py
"""

from __future__ import annotations

from pathlib import Path

HERE = Path(__file__).resolve().parent / "step3"

PAIRS = [
    ("""-- card it is pinned to the head's top right corner, and a long name wraps beside it;
-- in a table it is the title cell's first line, at the cell's top right.
local PLACES = {
    card = ';margin-left:auto;align-self:flex-start',
    cell = ';display:flex;justify-content:flex-end;margin:0 0 2px 0',
}""",
     """-- card it is pinned to the head's top right corner, and a long name wraps beside it;
-- in a table it sits on the title's line at the cell's right (see titled).
local PLACES = {
    card = ';margin-left:auto;align-self:flex-start',
    float = ';float:right;margin:0 0 2px 6px',
}"""),
    ("""local function drawTable(frame, spec, role, title, filled, cards)""",
     """-- A table's title cell with its row's box on the title's line. A cell of one
-- line (a name) is a flex row, the name then the box, so the column widens to
-- hold both; a cell of several lines (a whole card) has the box floated right
-- before its text, beside its first line.
local function titled(cell, level, row)
    if cell:find('<br', 1, true) or cell:find('\\n', 1, true) then
        return levelBox(level, row, 'float') .. cell
    end
    return '<div style="display:flex;align-items:flex-start;gap:6px"><div style="flex:1">' .. cell ..
        '</div>' .. levelBox(level, row) .. '</div>'
end

local function drawTable(frame, spec, role, title, filled, cards)"""),
    ("""                    cell = levelBox(level, row, 'cell') .. cell""",
     """                    cell = titled(cell, level, row)"""),
]


def main() -> None:
    copies = sorted(HERE.glob("Module_GameTable.live-*.txt"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))
    text = copies[-1].read_text(encoding="utf-8").replace("\r\n", "\n")
    for old, new in PAIRS:
        if text.count(old) != 1:
            raise SystemExit(f"{copies[-1].name}: not exactly once:\n{old}")
        text = text.replace(old, new, 1)
    out = HERE / "Module_GameTable.step5.txt"
    out.write_text(text, encoding="utf-8", newline="\n")
    print(f"{out.name} from {copies[-1].name}")


if __name__ == "__main__":
    main()
