-- Module:FriendBonuses: lays out the tables of Module:FriendBonuses/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:FriendBonuses|<table>}}. The tables: bonuses.
-- {{#invoke:FriendBonuses|formulas}} lists each formula the bonuses have been worked out by.

local T = require('Module:GameTable')

local values = T.values('FriendBonuses', 'bonuses')
local lang = mw.language.getContentLanguage()

local function day(iso)
    if not iso or iso == '' then return nil end
    return lang:formatDate('F j, Y', iso)
end

-- The days a bonus was offered: from its first build's day to the day the next
-- build stopped offering it, or to now.
local function offered(row)
    local from = day(row.from) or row.from_build
    local untilText = row['until'] and (day(row['until']) or row.until_build) or 'Current'
    return from .. ' &ndash; ' .. untilText
end

-- Where the server chooses the bonuses, what its list held when it was last read.
local function server(row)
    if not row.server or not row.server_read then return '' end
    return (row.in_server_list and 'Offered' or 'Not offered') .. ' at the ' .. day(row.server_read) .. ' read'
end

-- The Account Level box over a table of each bonus at that level: one column
-- per formula, the newest headed "Now", an older one by its days. The box and
-- the table share one calculator container, so every cell reads the box.
local BOX = 'atfriendLevel'

local function levelBox()
    return '<span class="gt-level"><b>Account Level</b> <span class="gtc-field" id="gtc-field-' .. BOX ..
        '" data-calculator-type="number" data-calculator-placeholder="N" data-calculator-min="0" data-calculator-size="6"' ..
        ' style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4"></span></span>'
end

local notes = T.notes('Data:Friend Bonuses Notes')

local function levelTable()
    local curves, names, seen = values.curves or {}, {}, {}
    local heads, by = {}, {}
    for at, curve in ipairs(curves) do
        by[at] = {}
        for _, one in ipairs(curve.formulas) do
            by[at][one.name] = one.formula
            if not seen[one.name] then seen[one.name] = true; names[#names + 1] = one.name end
        end
        heads[at] = at == 1 and 'Now' or ((day(curve.from) or curve.first) .. ' &ndash; ' ..
            (day((curves[at - 1] or {}).from) or curve.last))
    end
    local out = { '{| class="wikitable" style="text-align:center"', '! Bonus at your level' }
    for _, head in ipairs(heads) do out[#out + 1] = '! ' .. head end
    for row, name in ipairs(names) do
        out[#out + 1] = '|-'
        -- A note's name= on the bonuses table names the row here too.
        local note = notes.get('bonuses', name)
        out[#out + 1] = '| style="text-align:left" | ' .. (note and note.name or name)
        for at = 1, #heads do
            local formula = by[at][name]
            out[#out + 1] = '| ' .. (formula and ('<span class="gtc-field" id="gtc-field-' .. BOX .. '_' .. at .. '_' .. row ..
                '" data-calculator-type="plain" data-calculator-formula="atlevel(' .. BOX .. ', ' ..
                mw.text.encode(formula) .. ')" data-calculator-format="game"></span>%') or '&ndash;')
        end
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

local layout = {}

layout.bonuses = {
    caption = 'Friend Bonuses',
    form = 'table',
    columns = {
        { kind = 'plain', head = 'Bonus', id = 'name', field = 'name' },
        { kind = 'amount', head = 'Base', id = 'base', field = 'base', after = '%' },
        { kind = 'amount', head = 'Most', id = 'most', field = 'most', after = '%' },
        { kind = 'plain', head = 'Offered', id = 'offered', field = 'from_build', draw = offered },
    },
}

local p = T.subject('FriendBonuses', layout)

-- The bonuses table, then the level box over the table of each bonus at that level.
local drawBonuses = p.bonuses
function p.bonuses(frame)
    return drawBonuses(frame) .. '\n<div class="gtc-container">\n' .. levelBox() .. '\n' ..
        frame:preprocess(levelTable()) .. '\n</div>[[Category:Pages using gadget GameCalculator]]'
end

function p.formulas(frame)
    local out = {}
    for at, curve in ipairs(values.curves or {}) do
        local c = curve.curve
        out[#out + 1] = string.format("* '''%s &ndash; %s''': base &times; min(%s, %s + %s &times; L / (L + %s)), " ..
            'L the sender\'s Account Level up to {{Numdisplay|%d}}',
            day(curve.from) or curve.first, at == 1 and 'Current' or (day(values.curves[at - 1].from) or curve.last),
            c.cap, c.floor, c.scale, c.half, c.level_cap)
    end
    for _, share in ipairs(values.shares or {}) do
        out[#out + 1] = string.format('* +%s%% to every bonus with [[%s]]%s', share.percent, share.companion,
            share.plus and '+' or '')
    end
    return frame:preprocess(table.concat(out, '\n'))
end

return p