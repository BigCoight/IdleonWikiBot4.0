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
    return lang:formatDate('j F Y', iso)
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

-- The Account Level box, and one column per formula giving each bonus at that
-- level: the newest headed "At your level", an older one by its days. The box
-- and the table share one calculator container, so every cell reads the box.
local BOX = 'atfriendLevel'

local function levelBox()
    return '<span class="gt-level"><b>Account Level</b> <span class="gtc-field" id="gtc-field-' .. BOX ..
        '" data-calculator-type="number" data-calculator-placeholder="N" data-calculator-min="0" data-calculator-size="6"' ..
        ' style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4"></span></span>'
end

local function levelColumns()
    local out = {}
    for at, curve in ipairs(values.curves or {}) do
        local by = {}
        for _, one in ipairs(curve.formulas) do by[one.name] = one.formula end
        local head = at == 1 and 'At your level (%)' or ('At your level (%), ' .. (day(curve.from) or curve.first) ..
            ' &ndash; ' .. (day((values.curves[at - 1] or {}).from) or curve.last))
        out[#out + 1] = { kind = 'plain', head = head, id = 'at' .. at, field = 'name', draw = function(row)
            local formula = by[row.name]
            if not formula then return '&ndash;' end
            local id = BOX .. '_' .. at .. '_' .. row.name:gsub('[^%w]', '_')
            return '<span class="gtc-field" id="gtc-field-' .. id .. '" data-calculator-type="plain"' ..
                ' data-calculator-formula="atlevel(' .. BOX .. ', ' .. mw.text.encode(formula) .. ')"' ..
                ' data-calculator-format="game"></span>'
        end }
    end
    return out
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
for _, column in ipairs(levelColumns()) do
    table.insert(layout.bonuses.columns, #layout.bonuses.columns, column)
end

local p = T.subject('FriendBonuses', layout)

-- The table inside one calculator container with its level box above it.
local drawBonuses = p.bonuses
function p.bonuses(frame)
    return '<div class="gtc-container">' .. levelBox() .. '\n' .. drawBonuses(frame) ..
        '</div>[[Category:Pages using gadget GameCalculator]]'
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