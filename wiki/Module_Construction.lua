-- Draws Construction's flag requirements from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Construction/data.json and is written by the bot
-- from the game's own lists and rules. Do not edit that page: the next run
-- replaces it. This module is safe to edit -- it is presentation.
--
-- p.flags      the main board: each slot's flag requirement, X for a slot a
--              new account starts with open
-- p.tinyFlags  the tiny columns' requirements, left column then right
-- p.tinyCogs   the chance a new Tiny Cog is each tier, with no bonus to the roll
-- p.jewelCogs  each Jewel Cog tier: the chance a new one stops at it and reaches
--              it or better, and the boost it rolls

local data = mw.loadJsonData('Module:Construction/data.json')
local T = require('Module:GameTable')

local p = {}

local function cell(slot)
    return slot.open and 'X' or T.amount(slot.requirement)
end

local function count(list)
    local n = 0
    for _ in ipairs(list) do n = n + 1 end
    return n
end

function p.flags(frame)
    local width = count(data.flags[1])
    local columns, rows = {}, { { raw = '! colspan="' .. width .. '" | Main Board Flag Requirements' } }
    for column = 1, width do columns[column] = { id = tostring(column) } end
    for at, slots in ipairs(data.flags) do
        local cells = {}
        for column = 1, width do cells[tostring(column)] = cell(slots[column]) end
        rows[#rows + 1] = { key = at, cells = cells }
    end
    return T.draw(frame, { style = 'text-align:center;', head = false, columns = columns, rows = rows })
end

function p.tinyFlags(frame)
    local width = count(data.tinyFlags[1])
    local columns, heads = {}, {}
    for column = 1, width do
        columns[column] = { id = tostring(column) }
        heads[column] = 'Column ' .. column
    end
    local rows = { { raw = '! colspan="' .. width .. '" | Tiny Cogs' }, { raw = '! ' .. table.concat(heads, ' !! ') } }
    for at, slots in ipairs(data.tinyFlags) do
        local cells = {}
        for column = 1, width do cells[tostring(column)] = cell(slots[column]) end
        rows[#rows + 1] = { key = at, cells = cells }
    end
    return T.draw(frame, { style = 'text-align:center;', head = false, columns = columns, rows = rows })
end

function p.tinyCogs(frame)
    local rows = {}
    for _, one in ipairs(data.tinyCogs.tiers) do
        rows[#rows + 1] = { key = one.tier, cells = { tier = 'T' .. string.format('%d', one.tier), chance = T.chance(one.chance) } }
    end
    return T.draw(frame, { style = 'text-align:center;', caption = 'Tiny Cog Tiers', rows = rows,
        columns = { { id = 'tier', head = 'Tier' }, { id = 'chance', head = 'Chance' } } })
end

-- A boost range, low to high percent, or a dash for a tier that rolls none.
local function boost(range)
    if not range then return '—' end
    return T.amount(range[1]) .. '–' .. T.amount(range[2]) .. '%'
end

function p.jewelCogs(frame)
    local rows = {}
    for _, one in ipairs(data.jewelCogs) do
        rows[#rows + 1] = { key = one.name, cells = {
            type = '[[File:' .. one.name .. '.png|link=]] ' .. one.name,
            chance = T.chance(one.chance), better = T.chance(one.chanceOrBetter), boost = boost(one.boost),
        } }
    end
    return T.draw(frame, { caption = 'Jewel Cogs', rows = rows, columns = {
        { id = 'type', head = 'Type' }, { id = 'chance', head = 'Chance' },
        { id = 'better', head = 'Chance or Better' }, { id = 'boost', head = 'Boost Bonus' } } })
end

return p