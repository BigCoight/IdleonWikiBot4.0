"""Draft W25's level boxes onto a copy of Module:GameTable (decisions 3, 5, 16, 26).

Reads the base (the live text saved beside this file), applies exact,
asserted replacements and writes the draft beside it. Nothing is written to the
wiki.

    python .claude/scratch/W25/gametable_levelbox.py Module_GameTable.live-100529.lua
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

PER_LEVEL_OLD = """--- `+{% Build Rate` with 10 per level: `+{10 per level}% Build Rate`.
function p.perLevel(value)
    return '{' .. (string.format('%.10g', value)) .. ' per level}'
end
"""
PER_LEVEL_NEW = """--- `+{% Build Rate` with 10 per level: `+{10 per level}% Build Rate`, written by
--- Module:PerLevel so the GameCalculator gadget can compute it from a level box.
function p.perLevel(value)
    return require('Module:PerLevel').text({ kind = 'add', per = value })
end

"""

# The table form: the table is the box's scope; the row names its box; the box
# sits in the name cell (the first column where no column names a row).
HELPERS = """--- Level boxes (the GameCalculator gadget). A row whose cells hold a per-level
--- fill (Module:PerLevel's span.gt-per, counted by level) gets one level box;
--- the gadget turns every fill in the row into its value at that level. The box
--- is lvl<row key> (letters, digits and _), unique in its table, so a note's
--- GameCalculator formula can read it. A row's maxLevel caps it; it starts
--- at 0. `level = false` in the spec, or `|level=no` on the #invoke, draws none.
local function levelNames(frame, spec)
    local wanted = spec.level ~= false
    local asked = frame and frame.args and frame.args.level
    if asked == 'no' or asked == '0' or asked == 'false' then wanted = false end
    local names, used, any = {}, {}, false
    if not wanted then return names, false end
    for at, row in ipairs(spec.rows) do
        if not row.raw then
            local cells = noted(spec, row)
            local fill = false
            for _, column in ipairs(spec.columns) do
                for span in tostring(cells[column.id] or ''):gmatch('<span class="gt%-per"[^>]*>') do
                    if not span:find('data-counter=', 1, true) then fill = true end
                end
            end
            if fill then
                local name = 'lvl' .. tostring(row.key or at):gsub('[^%w_]', '_')
                if used[name] then name = name .. '_' .. at end
                used[name], names[row], any = true, name, true
            end
        end
    end
    return names, any
end

-- The box is a chip (the guide's card order puts it with the small fields): its
-- label Lv., its value the input the gadget makes of the field. The input holds
-- as many digits as the row's max level has (3 without a max), in the chip's
-- font, plus the 16px Chrome keeps for the number arrows (Firefox shows none);
-- the gadget copies the field's style onto it. On a
-- card the chip is pinned to the head's right end on one line, and a long name
-- wraps beside it.
local function levelBox(name, row, pinned)
    local max = row.maxLevel and string.format('%d', row.maxLevel)
    local digits = math.max(2, max and #max or 3)
    return '<span class="gt-chip gt-level" style="padding:1px 6px;gap:3px' ..
        (pinned and ';margin-left:auto;flex-shrink:0;white-space:nowrap' or '') ..
        '"><span class="gt-label">Lv.</span><span class="gt-value">' ..
        '<span class="gtc-field" id="gtc-field-' .. name ..
        '" data-calculator-type="number" data-calculator-placeholder="0" data-calculator-min="0"' ..
        (max and (' data-calculator-max="' .. max .. '"') or '') ..
        ' style="width:calc(' .. digits .. 'ch + 16px);appearance:textfield;-moz-appearance:textfield;' ..
        'font:inherit;padding:0 2px;border-width:1px;text-align:center"></span></span></span>'
end
"""

TABLE_OPEN_OLD = """local function drawTable(frame, spec, role, title, filled, cards)
    local out = { '{| class="' .. (spec.class or 'wikitable') .. ' gt-table' .. (cards and ' gt-ncards' or '') .. '"' .."""
TABLE_OPEN_NEW = HELPERS + """\nlocal function drawTable(frame, spec, role, title, filled, cards)
    local levels, anyLevel = spec.levels or {}, spec.anyLevel
    local out = { '{| class="' .. (spec.class or 'wikitable') .. ' gt-table' .. (cards and ' gt-ncards' or '') ..
        (anyLevel and ' gtc-container' or '') .. '"' .."""
TABLE_ROW_OLD = """            if row.line and row.line ~= '' then rowAttr = row.line end
            if note and note.row and note.row ~= '' then rowAttr = note.row end
            local attrs = row.attrs or {}
            for _, column in ipairs(spec.columns) do
                local cell = cells[column.id] or ''"""
TABLE_ROW_NEW = """            if row.line and row.line ~= '' then rowAttr = row.line end
            if note and note.row and note.row ~= '' then rowAttr = note.row end
            local level = levels[row]
            -- One entry a row marks the row; entries side by side (perRow) share a
            -- row, so each entry's cells carry its mark.
            local shared = (spec.perRow or 1) > 1
            if level and not shared then rowAttr = (rowAttr or '') .. ' data-gt-level="' .. level .. '"' end
            local attrs = row.attrs or {}
            for at, column in ipairs(spec.columns) do
                local cell = cells[column.id] or ''
                if level and (column.id == title or (not title and at == 1)) then
                    cell = cell .. ' ' .. levelBox(level, row)
                end"""

TABLE_CELL_OLD = """                if class ~= '' and not (attr and attr:find('class=', 1, true)) then
                    attr = 'class="' .. mw.text.trim(class) .. '"' .. (attr and (' ' .. attr) or '')
                end"""
TABLE_CELL_NEW = """                if class ~= '' and not (attr and attr:find('class=', 1, true)) then
                    attr = 'class="' .. mw.text.trim(class) .. '"' .. (attr and (' ' .. attr) or '')
                end
                if level and shared then attr = (attr and (attr .. ' ') or '') .. 'data-gt-level="' .. level .. '"' end"""

# Upgrade cards: the list is the scope; the card names its box; the box sits in
# the card's head, after the name.
CARDS_OPEN_OLD = """    local out = { '<div class="gt-up gt-pic-' .. box .. (title and '' or ' gt-up-untitled') .. folds .. '">' }"""
CARDS_OPEN_NEW = """    local levels = spec.levels or {}
    local out = { '<div class="gt-up gt-pic-' .. box .. (title and '' or ' gt-up-untitled') .. folds ..
        (spec.anyLevel and ' gtc-container' or '') .. '">' }"""
CARDS_LINE_OLD = """            local line = row.line or ''
            if note and note.row and note.row ~= '' then line = ' ' .. note.row end"""
CARDS_LINE_NEW = """            local line = row.line or ''
            if note and note.row and note.row ~= '' then line = ' ' .. note.row end
            if levels[row] then line = line .. ' data-gt-level="' .. levels[row] .. '"' end"""
CARDS_HEAD_OLD = """            local head = (image ~= '' and ('<span class="gt-pic">' .. image .. '</span>') or '') ..
                (title and ('<span class="gt-name">' .. (cells[title] or '') .. '</span>') or '')"""
CARDS_HEAD_NEW = """            local head = (image ~= '' and ('<span class="gt-pic">' .. image .. '</span>') or '') ..
                (title and ('<span class="gt-name">' .. (cells[title] or '') .. '</span>') or '') ..
                (levels[row] and levelBox(levels[row], row, true) or '')"""

DRAW_OLD = """    local form = formOf(frame, spec, role, title)
    local drawn"""
DRAW_NEW = """    local form = formOf(frame, spec, role, title)
    spec.levels, spec.anyLevel = levelNames(frame, spec)
    local drawn"""
DRAW_END_OLD = """    local out = { frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }), drawn }
    if spec.notes then"""
DRAW_END_NEW = """    local out = { frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }), drawn }
    -- The GameCalculator gadget loads only on pages in its category.
    if spec.anyLevel then out[#out + 1] = '[[Category:Pages using gadget GameCalculator]]' end
    if spec.notes then"""
DOC_OLD = """---   notes, name         the notes reader and the table's name in it; a note on"""
DOC_NEW = """---   level               false draws no level boxes (a row with a per-level fill
---                       gets one, see levelNames); an article's `|level=no` does
---                       the same; a row's `maxLevel` caps its box
---   notes, name         the notes reader and the table's name in it; a note on"""

PATCHES = [
    (PER_LEVEL_OLD, PER_LEVEL_NEW),
    (TABLE_OPEN_OLD, TABLE_OPEN_NEW),
    (TABLE_ROW_OLD, TABLE_ROW_NEW),
    (TABLE_CELL_OLD, TABLE_CELL_NEW),
    (CARDS_OPEN_OLD, CARDS_OPEN_NEW),
    (CARDS_LINE_OLD, CARDS_LINE_NEW),
    (CARDS_HEAD_OLD, CARDS_HEAD_NEW),
    (DRAW_OLD, DRAW_NEW),
    (DRAW_END_OLD, DRAW_END_NEW),
    (DOC_OLD, DOC_NEW),
]


def main() -> None:
    base = HERE / sys.argv[1]
    text = base.read_text(encoding="utf-8").replace("\r\n", "\n")
    for old, new in PATCHES:
        if text.count(old) != 1:
            raise SystemExit(f"not exactly once in {base.name}:\n{old[:120]}")
        text = text.replace(old, new, 1)
    out = HERE / "Module_GameTable.levelbox.lua"
    out.write_text(text, encoding="utf-8", newline="\n")
    print(out, len(text))


if __name__ == "__main__":
    main()
