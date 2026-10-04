"""Draft W25's box placement in a table: the level box at the cell's top right.

In a table the box was written after the title cell's text, so a cell holding a
whole card (the Farming markets) showed it at the bottom. The draft writes it
first in the cell, floated right. Reads the newest live copy in step3/ and
writes Module_GameTable.step4.txt beside it. Nothing is written to the wiki.

    python .claude/scratch/W25/step4_drafts.py
"""

from __future__ import annotations

from pathlib import Path

HERE = Path(__file__).resolve().parent / "step3"

PAIRS = [
    ("""-- card it is pinned to the head's top right corner, and a long name wraps beside it.
local function levelBox(name, row, pinned)""",
     """-- card it is pinned to the head's top right corner, and a long name wraps beside it;
-- in a table it is the title cell's first line, at the cell's top right.
local PLACES = {
    card = ';margin-left:auto;align-self:flex-start',
    cell = ';display:flex;justify-content:flex-end;margin:0 0 2px 0',
}

local function levelBox(name, row, place)"""),
    ("""        (pinned and ';margin-left:auto;align-self:flex-start' or '') .. '">' ..""",
     """        (PLACES[place] or '') .. '">' .."""),
    ("""                    cell = cell .. ' ' .. levelBox(level, row)""",
     """                    cell = levelBox(level, row, 'cell') .. cell"""),
    # A table row holding a box is drawn top-aligned, so the box sits at its
    # cell's top and the entries side by side keep their names level.
    ("""    local perRow = spec.perRow or 1
    local waiting, count, rowAttr = {}, 0, nil
    local function flush()
        if count == 0 then return end
        for _ = count + 1, perRow do
            for _ in ipairs(spec.columns) do waiting[#waiting + 1] = '' end
        end
        out[#out + 1] = '|-' .. (rowAttr and (rowAttr) or '')
        rowAttr = nil""",
     """    local perRow = spec.perRow or 1
    local waiting, count, rowAttr, boxed = {}, 0, nil, false
    -- A row holding a level box is top-aligned: the box keeps to its cell's top
    -- right, and entries side by side keep their names level.
    local function top(attr)
        attr = attr or ''
        for _, quote in ipairs({ '"', "'" }) do
            if attr:find('style=' .. quote, 1, true) then
                return (attr:gsub('style=' .. quote, 'style=' .. quote .. 'vertical-align:top;', 1))
            end
        end
        return attr .. ' style="vertical-align:top"'
    end
    local function flush()
        if count == 0 then return end
        for _ = count + 1, perRow do
            for _ in ipairs(spec.columns) do waiting[#waiting + 1] = '' end
        end
        out[#out + 1] = '|-' .. (boxed and top(rowAttr) or rowAttr or '')
        rowAttr, boxed = nil, false"""),
    ("""            if level and not shared then rowAttr = (rowAttr or '') .. ' data-gt-level="' .. level .. '"' end""",
     """            if level and not shared then rowAttr = (rowAttr or '') .. ' data-gt-level="' .. level .. '"' end
            if level then boxed = true end"""),
    ("""(levels[row] and levelBox(levels[row], row, true) or '')""",
     """(levels[row] and levelBox(levels[row], row, 'card') or '')"""),
]


def main() -> None:
    copies = sorted(HERE.glob("Module_GameTable.live-*.txt"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))
    text = copies[-1].read_text(encoding="utf-8").replace("\r\n", "\n")
    for old, new in PAIRS:
        if text.count(old) != 1:
            raise SystemExit(f"{copies[-1].name}: not exactly once:\n{old}")
        text = text.replace(old, new, 1)
    out = HERE / "Module_GameTable.step4.txt"
    out.write_text(text, encoding="utf-8", newline="\n")
    print(f"{out.name} from {copies[-1].name}")


if __name__ == "__main__":
    main()
