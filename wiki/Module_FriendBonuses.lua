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

-- One output per bonus for each formula: the newest unlabelled, an older one by its days.
local function outputs()
    local out = {}
    for at, curve in ipairs(values.curves or {}) do
        local label = at == 1 and '' or (' (' .. (day(curve.from) or curve.first) .. ' to ' ..
            (day((values.curves[at - 1] or {}).from) or curve.last) .. ')')
        local names = {}
        for name in pairs(curve.formulas) do names[#names + 1] = name end
        table.sort(names)
        for _, name in ipairs(names) do
            out[#out + 1] = { name .. label, curve.formulas[name] }
        end
    end
    return out
end

local layout = {}

layout.bonuses = {
    caption = 'Friend Bonuses',
    form = 'table',
    at_level = { name = 'friendLevel', label = 'Account Level', least = 0, outputs = outputs() },
    columns = {
        { kind = 'plain', head = 'Bonus', id = 'name', field = 'name' },
        { kind = 'amount', head = 'Base', id = 'base', field = 'base', after = '%' },
        { kind = 'amount', head = 'Most', id = 'most', field = 'most', after = '%' },
        { kind = 'plain', head = 'Offered', id = 'offered', field = 'from_build', draw = offered },
        { kind = 'plain', head = 'Server', id = 'server', field = 'name', draw = server },
    },
}

local p = T.subject('FriendBonuses', layout)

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
