"""Draft W25's step 3: the last Calculator-gadget fields onto the rows' level boxes.

Reads each page's live copy (saved in .claude/scratch/W25/step3/ as
<page>.live-<revid>.txt), applies exact, asserted replacements and writes the
drafts beside them as <page>.step3.txt. Nothing is written to the wiki.

- Module:GameTable: a row also gets its level box when a cell's calculator
  formula names the box (lvl<key>), so a note or a module can compute from a
  row that prints no fill.
- Module:Tesseract: each row's box is capped at the upgrade's max level.
- Data:Tesseract Notes: the three calculator notes read their rows' boxes.
- Module:CoralReef: a coral's cost is the next level's, read from its box.
- Module:Farming: the Exotic Market's bonuses are Module:PerLevel fills.

    python .claude/scratch/W25/step3_drafts.py
"""

from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent / "step3"

GAMETABLE = [
    ("""--- Level boxes (the GameCalculator gadget). A row whose cells hold a per-level
--- fill (Module:PerLevel's span.gt-per, counted by level) gets one level box;
--- the gadget turns every fill in the row into its value at that level. The box
--- is lvl<row key> (letters, digits and _), unique in its table, so a note's
--- GameCalculator formula can read it. A row's maxLevel caps it; it starts
--- at 0. `level = false` in the spec, or `|level=no` on the #invoke, draws none.""",
     """--- Level boxes (the GameCalculator gadget). A row whose cells hold a per-level
--- fill (Module:PerLevel's span.gt-per, counted by level) gets one level box;
--- the gadget turns every fill in the row into its value at that level. The box
--- is lvl<row key> (letters, digits and _), unique in its table, so a note's
--- GameCalculator formula can read it; a row whose cell holds a formula naming
--- its box gets the box too, fill or not. A row's maxLevel caps it; it starts
--- at 0. `level = false` in the spec, or `|level=no` on the #invoke, draws none."""),
    ("""            local cells = noted(spec, row)
            local fill = false
            for _, column in ipairs(spec.columns) do
                for span in tostring(cells[column.id] or ''):gmatch('<span class="gt%-per"[^>]*>') do
                    if not span:find('data-counter=', 1, true) then fill = true end
                end
            end
            if fill then
                local name = 'lvl' .. tostring(row.key or at):gsub('[^%w_]', '_')
                if used[name] then name = name .. '_' .. at end""",
     """            local cells = noted(spec, row)
            local name = 'lvl' .. tostring(row.key or at):gsub('[^%w_]', '_')
            local fill = false
            for _, column in ipairs(spec.columns) do
                local cell = tostring(cells[column.id] or '')
                for span in cell:gmatch('<span class="gt%-per"[^>]*>') do
                    if not span:find('data-counter=', 1, true) then fill = true end
                end
                if cell:find('formula', 1, true) and cell:find('%f[%w_]' .. name .. '%f[^%w_]') then fill = true end
            end
            if fill then
                if used[name] then name = name .. '_' .. at end"""),
]

GAMETABLE += [
    ("""-- card it is pinned to the head's right end, and a long name wraps beside it.""",
     """-- card it is pinned to the head's top right corner, and a long name wraps beside it."""),
    ("""        (pinned and ';margin-left:auto' or '') .. '">' ..""",
     """        (pinned and ';margin-left:auto;align-self:flex-start' or '') .. '">' .."""),
]

TESSERACT = [
    ("""            max = one.maxLevel and T.amount(one.maxLevel) or '',
        } }""",
     """            max = one.maxLevel and T.amount(one.maxLevel) or '',
        }, maxLevel = one.maxLevel }"""),
]

STYLE = "style=color: #358510; font-weight: bold"


def tesseract_notes(text: str) -> str:
    """The three calculator notes on GameCalculator, reading their rows' level boxes."""
    text = text.replace("{{calculator|", "{{GameCalculator|")
    pairs = [
        # Each note's own level input goes: the row's box stands for it.
        ("{{GameCalculator|id=lvl5|placeholder=Level|size=5}}<br>\n", ""),
        ("{{GameCalculator|id=lvl23|placeholder=Level|size=5}}<br>\n", ""),
        ("<br>{{GameCalculator|id=lvl39|placeholder=Level|size=5|max=50|min=0}}}}", "}}"),
        # The quality reads the row's box; before a level is typed it shows its curve.
        (f"formula=round(lvl5*5*max(1,bonus39))|type=plain|{STYLE}|default=5}}}}",
         f"formula=round(lvlWand_Drops*5*max(1,bonus39))|type=plain|{STYLE}|NaN-text={{5 per level}}"
         f"|default={{5 per level&#125;}}}}"),
        (f"formula=round(lvl23*5*max(1,bonus39))|type=plain|{STYLE}|default=5}}}}",
         f"formula=round(lvlRing_Drops*5*max(1,bonus39))|type=plain|{STYLE}|NaN-text={{5 per level}}"
         f"|default={{5 per level&#125;}}}}"),
        # Fractal Tesseract's multiplier is 1 until its level is typed.
        ("formula=1+(lvl39*0.01)|", "formula=1+(coalesce(lvlFractal_Tesseract,0)*0.01)|"),
    ]
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit(f"Data:Tesseract Notes: not exactly once:\n{old}")
        text = text.replace(old, new)
    if re.search(r"\blvl(5|23|39)\b", text):
        raise SystemExit("Data:Tesseract Notes: an old level id is left")
    return text


CORALREEF = [
    ("""-- The {{calculator}} pair: a level, and that level's cost. A level costs
-- base x growth^(level - 1), rounded up, as the reef's screen shows it.
local function calculator(one)
    local id = 'coral' .. one.index
    return 'Level: {{calculator|id=' .. id .. '_lvl|default=1|max=' .. figure(one.maxLevel) ..
        '|min=1|size=10}}<br/>Cost: {{calculator|id=' .. id .. '_cost|formula=ceil(' ..
        figure(one.costBase) .. '*(pow(' .. figure(one.costGrowth) .. ',' .. id .. '_lvl-1)))|default=' ..
        figure(math.ceil(one.costBase)) .. '|type=plain}}'
end""",
     """-- The next level's cost at the level in the coral's level box (lvl<index>,
-- drawn by Module:GameTable because the formula names it): base x
-- growth^(levels owned), rounded up, in full as the reef's screen shows it.
-- Before a level is typed it is the first level's cost; at the most levels
-- there is none.
local function nextCost(one)
    local level = 'coalesce(lvl' .. one.index .. ', 0)'
    return "Next level: '''{{GameCalculator|type=plain|format=full|formula=ifless(" .. level .. ', ' ..
        figure(one.maxLevel) .. ', ceil(' .. figure(one.costBase) .. ' * pow(' .. figure(one.costGrowth) ..
        ', ' .. level .. ')), 0/0)|NaN-text=none (max level)|default=' ..
        T.amount(math.ceil(one.costBase)) .. "}}'''"
end"""),
    ("""            growth = figure(one.costGrowth), costs = calculator(one),
        } }""",
     """            growth = figure(one.costGrowth), costs = nextCost(one),
        }, maxLevel = one.maxLevel }"""),
    ("""--            folded inside it), most levels, first cost, cost growth, a cost calculator""",
     """--            folded inside it), most levels, first cost, cost growth, the next
--            level's cost at the coral's level box"""),
    ("""            { id = 'growth', head = 'Cost increase multi' }, { id = 'costs', head = 'Level Costs' } },""",
     """            { id = 'growth', head = 'Cost increase multi' }, { id = 'costs', head = 'Level Cost' } },"""),
]

FARMING = [
    ("""-- p.exotic     the Exotic Market: picture, name, a level box and the bonus at
--              that level, and when it is next on sale (Module:ExoticMarket)""",
     """-- p.exotic     the Exotic Market: picture, name, the bonus over the level (the
--              row's level box) and when it is next on sale (Module:ExoticMarket)"""),
    ("""-- An Exotic upgrade's bonus over a level, from its curve, in the gadget's
-- formula language: per x level (add), or x1 x level / (x2 + level) (decay).
-- `scale` divides the bonus (100 for the game's } multiplier); `level` is the
-- formula's level field.
local function exoticCurve(curve, scale, level)
    if curve.kind == 'decay' then
        return figure(curve.x1 / scale) .. ' * ' .. level .. ' / (' .. figure(curve.x2) .. ' + ' .. level .. ')'
    end
    return figure(curve.per / scale) .. ' * ' .. level
end

-- The bonus cell: the game's text with { as the bonus and } as 1 + the bonus in
-- hundredths, each rounded to two places as the market draws them, and $ as
-- the bonus rounded up. Before a level is typed each reads as its curve, in
-- Module:PerLevel's bare notation (the field is this row's own calculator, so no
-- level-box span); the game's text carries the x after }. The closing brace is
-- &#125; so the template call does not take it.
local function exoticText(one, level)
    local function field(formula, notation)
        return "'''{{Calculator|type=plain|formula=" .. formula .. '|default=' ..
            notation:gsub('}$', '&#125;') .. "}}'''"
    end
    local curve = one.curve
    return T.text(one.text, {
        ['{'] = field('round(' .. exoticCurve(curve, 1, level) .. ', 2)', PerLevel.plain(curve, 'value')),
        ['}'] = field('round(1 + ' .. exoticCurve(curve, 100, level) .. ', 2)', PerLevel.plain(curve, 'multi')),
        ['$'] = field('ceil(' .. exoticCurve(curve, 1, level) .. ')', PerLevel.plain(curve, 'up')),
    })
end

-- The Exotic Market, in the game's order. Each row's level box is lvl<index>,
-- the game's row number; the row's anchor is its name.
function p.exotic(frame)
    local when = require('Module:ExoticMarket')._when
    local rows = {}
    for _, one in ipairs(data.exotic) do
        local level = 'lvl' .. string.format('%d', one.index)
        rows[#rows + 1] = { key = one.name, attrs = { image = 'id="' .. one.name .. '"' }, cells = {
            image = '[[File:FarmCrop' .. string.format('%d', one.cropId) .. '.png|link=]]',
            name = "'''" .. T.name(one.name) .. "'''",
            effect = '{{Calculator|id=' .. level .. '|placeholder=Level|size=5|min=0}}<br>' .. exoticText(one, level),""",
     """-- The bonus cell: the game's text with { as the bonus, } as 1 + the bonus in
-- hundredths (the game's text carries the x after it) and $ as the bonus
-- rounded up, each a Module:PerLevel fill of the upgrade's curve, so the row's
-- level box (Module:GameTable) computes it.
local function exoticText(one)
    local curve = one.curve
    return T.text(one.text, {
        ['{'] = PerLevel.text(curve, 'value'),
        ['}'] = PerLevel.text(curve, 'multi'),
        ['$'] = PerLevel.text(curve, 'up'),
    })
end

-- The Exotic Market, in the game's order; the row's anchor is its name.
function p.exotic(frame)
    local when = require('Module:ExoticMarket')._when
    local rows = {}
    for _, one in ipairs(data.exotic) do
        rows[#rows + 1] = { key = one.name, attrs = { image = 'id="' .. one.name .. '"' }, cells = {
            image = '[[File:FarmCrop' .. string.format('%d', one.cropId) .. '.png|link=]]',
            name = "'''" .. T.name(one.name) .. "'''",
            effect = exoticText(one),"""),
]

DRAFTS = [
    ("Module_GameTable", GAMETABLE),
    ("Module_Tesseract", TESSERACT),
    ("Data_Tesseract_Notes", tesseract_notes),
    ("Module_CoralReef", CORALREEF),
    ("Module_Farming", FARMING),
]


def live_copy(stem: str) -> Path:
    found = sorted(HERE.glob(f"{stem}.live-*.txt"), key=lambda p: int(p.stem.rsplit("-", 1)[1]))
    if not found:
        raise SystemExit(f"no live copy of {stem}")
    return found[-1]


def main() -> None:
    for stem, change in DRAFTS:
        base = live_copy(stem)
        text = base.read_text(encoding="utf-8").replace("\r\n", "\n")
        if callable(change):
            text = change(text)
        else:
            for old, new in change:
                if text.count(old) != 1:
                    raise SystemExit(f"{base.name}: not exactly once:\n{old[:200]}")
                text = text.replace(old, new, 1)
        out = HERE / f"{stem}.step3.txt"
        out.write_text(text, encoding="utf-8", newline="\n")
        print(f"{out.name} from {base.name}")


if __name__ == "__main__":
    main()
