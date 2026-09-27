-- Draws The Caverns' tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Caverns/data.json and is written by the bot
-- from the game's own rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.villagerExp  one villager's EXP table: villager=<name>, from=<first level>,
--               to=<last level>. The EXP each level takes to finish, laid
--               out in three column pairs as the villager pages have them.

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

return p
