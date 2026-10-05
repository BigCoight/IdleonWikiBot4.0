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
-- p.basicCogs  each basic cog body: its picture on each cog tier that can roll it
-- p.boostCogs  each boost area: its chance on each cog tier, given a boost
-- p.boostBonuses each stat a boost raises: its chance and range on each tier
-- p.refineryRanks each salt rank: cost multiplier, power per cycle and cap,
--              the cycles to rank up and the power per material
-- p.salts      each salt's materials and what it costs to unlock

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
    return T.draw(frame, { style = 'text-align:center;', head = false, caption = frame.args.caption or 'Flags',
        columns = columns, rows = rows })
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
    return T.draw(frame, { style = 'text-align:center;', head = false, caption = frame.args.caption or 'Tiny Flags',
        columns = columns, rows = rows })
end

-- Each tier: the chance a new Tiny Cog is it, and what each kind of cog gives
-- at it, as the board writes it: a multiplier, its label the board's.
function p.tinyCogs(frame)
    local columns = { { id = 'tier', head = 'Tier' }, { id = 'chance', head = 'Chance' } }
    for at, kind in ipairs(data.tinyCogs.bonuses or {}) do
        columns[#columns + 1] = { id = 'k' .. at, head = mw.text.trim((kind.label:gsub('^x%s*', ''))) }
    end
    local rows = {}
    for at, one in ipairs(data.tinyCogs.tiers) do
        local cells = { tier = 'T' .. string.format('%d', one.tier), chance = T.chance(one.chance) }
        for k, kind in ipairs(data.tinyCogs.bonuses or {}) do
            local multi = kind.multipliers[at]
            cells['k' .. k] = multi and (string.format('%.10g', multi) .. 'x') or '&mdash;'
        end
        rows[#rows + 1] = { key = one.tier, cells = cells }
    end
    return T.draw(frame, { form = 'table', style = 'text-align:center;', caption = 'Tiny Cog Tiers', rows = rows, columns = columns })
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

-- Notes on the boost tables: the wiki's own descriptions of each stat.
local notes
local function reader()
    notes = notes or T.notes('Data:Construction Notes')
    return notes
end

local function percent(value)
    return T.amount(math.floor(value * 10000 + 0.5) / 100) .. '%'
end

-- The cog pictures' words for a tier and an area, where they are not the game's.
local TIER_FILE = { Ulti = 'Ultimate' }
local AREA_FILE = { corners = 'Corner' }

local function areaFile(area)
    return AREA_FILE[area] or mw.getContentLanguage():ucfirst(area)
end

-- The pictures' word for a body, where it is not the game's: the broken body
-- is the plain word, and A0 and A4 are the word with B.
local BODY_FILE = { A00 = 'Cog', A0 = 'CogB', A4 = 'DeckeredB' }

-- A tier rolls a body of rank 0 to its most; the broken body on every tier.
-- The first tier is given below every threshold, from level 1.
function p.basicCogs(frame)
    local cogs = data.basicCogs
    local columns = { { id = 'type', head = 'Type' } }
    for at, tier in ipairs(cogs.tiers) do
        columns[#columns + 1] = { id = 't' .. at,
            head = (TIER_FILE[tier.name] or tier.name) .. ' (Lvl ' .. string.format('%d', tier.fromLevel or 1) .. '+)' }
    end
    local rows = {}
    for _, body in ipairs(cogs.bodies) do
        local cells = { type = body.rank and body.name or (body.name .. ' (Broken)') }
        for at, tier in ipairs(cogs.tiers) do
            cells['t' .. at] = (body.rank == nil or body.rank <= tier.most)
                and ('[[File:' .. (BODY_FILE[body.code] or body.name) .. '_' .. (TIER_FILE[tier.name] or tier.name) .. '.png|45px]]')
                or 'Not Available'
        end
        rows[#rows + 1] = { key = body.code, cells = cells }
    end
    return T.draw(frame, { name = 'basicCogs', notes = reader(), form = 'table', class = 'wikitable mw-collapsible',
        style = 'text-align: center; width:100%;', caption = frame.args.caption or 'Basic Cogs', columns = columns, rows = rows })
end

function p.boostCogs(frame)
    local columns, order, byArea = { { id = 'type', head = 'Type' } }, {}, {}
    for at, tier in ipairs(data.boostCogs) do
        columns[#columns + 1] = { id = 't' .. at, head = (TIER_FILE[tier.name] or tier.name) .. ' (' .. percent(tier.boostChance) .. ')' }
        for _, one in ipairs(tier.areas) do
            if not byArea[one.area] then
                byArea[one.area] = { name = one.name, cells = {} }
                order[#order + 1] = one.area
            end
            byArea[one.area].cells['t' .. at] = percent(one.chance) .. ' [[File:' .. areaFile(one.area) .. '_' ..
                (TIER_FILE[tier.name] or tier.name) .. '.png|45px]]'
        end
    end
    columns[#columns + 1] = { id = 'area', head = 'Boost Area' }
    local rows = {}
    for _, area in ipairs(order) do
        local found = byArea[area]
        local cells = { type = found.name .. ' (' .. areaFile(area) .. ')', area = '[[File:' .. found.name .. ' Boost.png]]' }
        for at = 1, #columns - 2 do cells['t' .. at] = found.cells['t' .. at] or 'Not Available' end
        rows[#rows + 1] = { key = area, cells = cells }
    end
    return T.draw(frame, { name = 'boostCogs', notes = reader(), form = 'table', class = 'wikitable mw-collapsible',
        style = 'text-align: center; width:100%;', caption = 'Boost Cogs', rows = rows, columns = columns })
end

function p.boostBonuses(frame)
    local order, byLabel = {}, {}
    for _, tier in ipairs(data.boostCogs) do
        for _, one in ipairs(tier.stats) do
            if not byLabel[one.label] then
                byLabel[one.label] = { chances = {}, ranges = {} }
                order[#order + 1] = one.label
            end
            local name = tier.name
            table.insert(byLabel[one.label].chances, name .. ': ' .. percent(one.chance))
            table.insert(byLabel[one.label].ranges, name .. ': ' .. T.amount(one.range[1]) .. '-' .. T.amount(one.range[2]) .. '%')
        end
    end
    local rows = {}
    for _, label in ipairs(order) do
        rows[#rows + 1] = { key = label, cells = {
            type = " .. label .. ", chance = table.concat(byLabel[label].chances, '<br />'),
            strength = table.concat(byLabel[label].ranges, '<br />'),
        } }
    end
    return T.draw(frame, { name = 'boostBonuses', notes = reader(), form = 'table', class = 'wikitable mw-collapsible',
        caption = 'Boost Bonuses', rows = rows, columns = {
            { id = 'type', head = 'Type' }, { id = 'chance', head = 'Chance' }, { id = 'strength', head = 'Strength' } } })
end

function p.refineryRanks(frame)
    local rows = {}
    for _, one in ipairs(data.refineryRanks) do
        rows[#rows + 1] = { key = one.rank, cells = {
            rank = string.format('%d', one.rank) .. '★', cost = T.amount(one.costMulti) .. 'x',
            cycle = T.amount(one.perCycle) .. 'x', cap = T.amount(one.cap),
            cycles = T.amount(math.floor(one.cap / one.perCycle)), efficiency = percent(one.perCycle / one.costMulti),
        } }
    end
    return T.draw(frame, { name = 'refineryRanks', form = 'table', class = 'wikitable mw-collapsible', style = 'text-align:center;',
        caption = 'Refinery Salt Production', rows = rows, columns = {
            { id = 'rank', head = 'Rank' }, { id = 'cost', head = 'Cost Multi.' }, { id = 'cycle', head = 'Power/Cycle' },
            { id = 'cap', head = 'Power Cap' }, { id = 'cycles', head = 'Cycles to Rank' }, { id = 'efficiency', head = 'Efficiency' } } })
end

function p.salts(frame)
    local most = 0
    for _, one in ipairs(data.salts) do
        local n = 0
        for _ in ipairs(one.costs) do n = n + 1 end
        most = math.max(most, n)
    end
    local columns = { { id = 'salt', head = 'Salt Tier' } }
    for at = 1, most do columns[#columns + 1] = { id = 'r' .. at, head = 'Resource ' .. at } end
    columns[#columns + 1] = { id = 'unlock', head = 'Unlock Cost' }
    local rows = {}
    for _, one in ipairs(data.salts) do
        local cells = { salt = '{{ItemDisplay|' .. one.salt .. '}}',
            unlock = one.unlock and (T.amount(one.unlock) .. ' [[File:' .. one.unlockSalt .. '.png|50px|link=' .. one.unlockSalt .. ']]') or '' }
        for at, part in ipairs(one.costs) do
            cells['r' .. at] = T.amount(part.quantity) .. ' [[File:' .. part.item .. '.png|50px|link=' .. part.item .. ']]'
        end
        rows[#rows + 1] = { key = one.salt, cells = cells }
    end
    return T.draw(frame, { name = 'salts', form = 'upgrade', class = 'wikitable sortable mw-collapsible', style = 'clear:left; width:100%;',
        caption = 'Refinery', rows = rows, columns = columns })
end

return p
