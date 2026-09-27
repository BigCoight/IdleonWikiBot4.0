-- Draws The Caverns' tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Caverns/data.json and is written by the bot
-- from the game's own rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.villagerExp  one villager's EXP table: villager=<name>, from=<first level>,
--               to=<last level>. The EXP each level takes to finish, laid
--               out in three column pairs as the villager pages have them.
-- p.layers       one layered cavern's table: cavern=<0 Motherlode, 1 Undying
--               Hive, 2 Evertree, 3 fishing>, to=<last layer>, resource=<the
--               column's word>, caption=. The efficiency the screen shows and
--               the resource each layer takes, in two column pairs.

local data = mw.loadJsonData('Module:Caverns/data.json')
local Numbers = require('Module:NumberFormater')
local p = {}

-- What the wiki calls each villager, by the game's index. The game names them
-- only by role (Explorer, Engineer, Conjuror, Measurer, Librarian). Editors
-- keep this, one line per villager.
local NAMES = {
    Polonai = 0,
    Kaipu = 1,
    Cosmo = 2,
    Minau = 3,
    Bolaia = 4,
}

-- The column pairs a table is laid out in.
local COLUMNS = 3

-- Every amount is drawn as {{Numdisplay}} draws it: the game's own notation,
-- the exact figure on hover. '%.0f' writes the whole number out in full, which
-- NumberFormater needs: it refuses exponent notation.
local function amount(value)
    if value == nil then return '&mdash;' end
    return Numbers.formatnumberwithtootip(string.format('%.0f', value))
end

local function villager(name)
    local index = NAMES[name]
    if index == nil then return nil end
    for _, one in ipairs(data.villagers) do
        if one.villager == index then return one end
    end
    return nil
end

function p.villagerExp(frame)
    local one = villager(frame.args.villager)
    local first = tonumber(frame.args.from) or 2
    local last = tonumber(frame.args.to)
    if one == nil or last == nil or last < first then
        return '<span class="error">Caverns villagerExp needs villager=, from= and to=</span>'
    end
    -- `exp[k]` finishes level k, so reaching level L takes `exp[L - 1]`.
    local exp = {}
    for level, value in ipairs(one.exp) do exp[level + 1] = value end

    local per = math.ceil((last - first + 1) / COLUMNS)
    local heads = {}
    for _ = 1, COLUMNS do heads[#heads + 1] = 'Level!!Xp required' end
    local out = {
        '{| class="wikitable mw-collapsible mw-collapsed"',
        '|+ EXP Requirements',
        '!' .. table.concat(heads, '!!'),
    }
    for row = 0, per - 1 do
        local cells = {}
        for column = 0, COLUMNS - 1 do
            local level = first + column * per + row
            if level <= last then
                cells[#cells + 1] = tostring(level) .. '||' .. amount(exp[level])
            end
        end
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. table.concat(cells, '||')
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

function p.layers(frame)
    local wanted = tonumber(frame.args.cavern)
    local last = tonumber(frame.args.to)
    local resource = frame.args.resource or ''
    local cavern
    for _, one in ipairs(data.layers) do
        if one.cavern == wanted then cavern = one end
    end
    if cavern == nil or last == nil or resource == '' then
        return '<span class="error">Caverns layers needs cavern=, to= and resource=</span>'
    end
    local rows = {}
    for _, row in ipairs(cavern.layers) do
        if row.layer <= last then rows[row.layer] = row end
    end
    local pairs_ = 2
    local per = math.ceil(last / pairs_)
    local heads = {}
    for _ = 1, pairs_ do heads[#heads + 1] = 'Layer!!Eff!!' .. resource end
    local out = { '{| class="wikitable"' }
    local caption = frame.args.caption
    if caption and caption ~= '' then out[#out + 1] = '|+ ' .. caption end
    out[#out + 1] = '!' .. table.concat(heads, '!!')
    for at = 1, per do
        local cells = {}
        for column = 0, pairs_ - 1 do
            local row = rows[at + column * per]
            if row then
                cells[#cells + 1] = tostring(row.layer) .. '||' .. amount(row.efficiency) ..
                    '||' .. amount(row.required)
            end
        end
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. table.concat(cells, '||')
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

-- One rule-per-step table: grid=<name in the data's grids>, heads=<the
-- column headings of one group, comma-separated, the step's first>,
-- groups=<how many groups side by side>, caption=, collapsed=yes.
function p.grid(frame)
    local rows = data.grids[frame.args.grid or '']
    local heads = mw.text.split(frame.args.heads or '', ',', true)
    local groups = tonumber(frame.args.groups) or 1
    if rows == nil or #heads < 2 then
        return '<span class="error">Caverns grid needs grid= and heads=</span>'
    end
    local list = {}
    for _, row in ipairs(rows) do list[#list + 1] = row end
    local per = math.ceil(#list / groups)
    local head = {}
    for _ = 1, groups do head[#head + 1] = table.concat(heads, '!!') end
    local class = 'wikitable'
    if frame.args.collapsed == 'yes' then class = class .. ' mw-collapsible mw-collapsed' end
    local out = { '{| class="' .. class .. '"' }
    local caption = frame.args.caption
    if caption and caption ~= '' then out[#out + 1] = '|+ ' .. caption end
    out[#out + 1] = '!' .. table.concat(head, '!!')
    for at = 1, per do
        local cells = {}
        for group = 0, groups - 1 do
            local row = list[at + group * per]
            if row then
                local one = { tostring(row.at) }
                for _, value in ipairs(row.values) do one[#one + 1] = amount(value) end
                cells[#cells + 1] = table.concat(one, '||')
            end
        end
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. table.concat(cells, '||')
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

return p
