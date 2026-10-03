-- Draws World 1 and 2's skilling tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Skilling/data.json and is written by the bot from the
-- game's own lists and rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. What the game does not
-- state (a node's wiki name, an area no map holds) is on Data:Skilling Notes.
--
-- p.nodes        one skill's nodes (skill=Mining, Choppin, Catching or Spelunking; the
--                page's own by default): the efficiency each yield needs, with
--                no other bonus, the EXP and the area. Each node's item also
--                stores its source for the item's page ({{Sources/datarow}}).
-- p.fish         every fishing pool's fish by depth
-- p.anvilPoints  the monster drops Anvil points are bought with, per step
-- p.forgeTimes   each ore the forge smelts: ores and seconds a bar
-- p.oils         each oil barrel's boost and the chance a bar uses it up

local data = mw.loadJsonData('Module:Skilling/data.json')
local T = require('Module:GameTable')

local p = {}

local notes
local function reader()
    notes = notes or T.notes('Data:Skilling Notes')
    return notes
end

-- A whole number as the tables write it.
local function whole(value)
    return string.format('%d', value)
end

function p.nodes(frame)
    local skill = frame.args.skill or mw.title.getCurrentTitle().text
    local nodes = data.nodes[skill]
    if not nodes then
        return '<span class="error">Module:Skilling: skill=' .. mw.text.nowiki(skill) .. ' is not Mining, Choppin, Catching or Spelunking</span>'
    end
    -- Each skill's notes are their own table, so a page reads only its own.
    local name = mw.ustring.lower(skill)
    local rows = {}
    for _, one in ipairs(nodes) do
        local named = (reader().get(name, one.id) or {}).wikiName or one.name
        local areas = {}
        for _, area in ipairs(one.areas) do areas[#areas + 1] = T.area(area) end
        rows[#rows + 1] = { key = one.id, cells = {
            name = '[[' .. named .. ']]',
            image = '[[File:' .. named .. '.png|50px|link=' .. named .. ']]',
            product = '{{ItemDisplay|' .. one.product .. '}}' ..
                '{{Sources/datarow|Item=' .. one.product .. '|Source=' .. skill .. '-' .. named ..
                '|Link=' .. skill .. '|SpecialText=[[' .. named .. ']]|Category=Skilling}}',
            first = T.amount(one.firstChance), every = T.amount(one.everyHit),
            two = T.amount(one.twoItems), three = T.amount(one.threeItems), four = T.amount(one.fourItems),
            exp = T.amount(one.exp), area = #areas > 0 and table.concat(areas, '<br>') or '&mdash;',
        } }
    end
    return T.draw(frame, { name = name, notes = reader(), class = 'wikitable sortable mw-collapsible',
        caption = frame.args.caption or skill, rows = rows, columns = {
            { id = 'name', head = 'Name' }, { id = 'image', head = 'Image', align = 'center' },
            { id = 'product', head = 'Product' }, { id = 'first', head = 'First Chance' }, { id = 'every', head = '100%' },
            { id = 'two', head = 'x2' }, { id = 'three', head = 'x3' }, { id = 'four', head = 'x4' },
            { id = 'exp', head = 'XP' }, { id = 'area', head = 'Area' } } })
end

-- The depths a pool's slots are, from the first, as the fishing screen colours them.
local DEPTHS = { 'green', 'yellow', 'red', 'purple' }

function p.fish(frame)
    local rows = {}
    for _, one in ipairs(data.fish) do
        local depth = DEPTHS[one.depth + 1] or whole(one.depth + 1)
        rows[#rows + 1] = { key = one.pool .. ' ' .. whole(one.depth + 1), cells = {
            fish = '{{ItemDisplay|' .. one.fish .. '}}', pool = one.pool,
            depth = mw.getContentLanguage():ucfirst(depth) .. ' <span style="color:' .. depth ..
                '; font-weight:bold;">X</span>',
            efficiency = T.amount(one.efficiency), exp = T.amount(one.exp), attack = T.amount(one.attack),
        } }
    end
    return T.draw(frame, { name = 'fish', notes = reader(), class = 'wikitable sortable', rows = rows, columns = {
        { id = 'fish', head = 'Fish' }, { id = 'pool', head = 'Type' }, { id = 'depth', head = 'Depth' },
        { id = 'efficiency', head = 'Min. Efficiency' }, { id = 'exp', head = 'Base EXP' }, { id = 'attack', head = 'Attack' } } })
end

function p.anvilPoints(frame)
    local rows = {}
    for _, one in ipairs(data.anvilPoints) do
        local points = whole(one.from) .. '-' .. whole(one.to)
        rows[#rows + 1] = { key = points, cells = {
            points = points, drop = '{{ItemDisplay|' .. one.item .. '}}', quantity = T.amount(one.total),
        } }
    end
    return T.draw(frame, { name = 'anvilPoints', notes = reader(), class = 'wikitable sortable mw-collapsible',
        caption = 'Anvil Point Costs - Monster Drops', rows = rows, columns = {
            { id = 'points', head = 'Points' }, { id = 'drop', head = 'Monster Drop' }, { id = 'quantity', head = 'Quantity' } } })
end

function p.forgeTimes(frame)
    local rows = {}
    for _, one in ipairs(data.forge.ores) do
        rows[#rows + 1] = { key = one.ore, cells = {
            ore = '{{ItemDisplay|' .. one.ore .. '}} x' .. T.amount(one.ores),
            time = T.amount(one.seconds) .. ' Seconds ({{#invoke:SecondsToTime|Main|Time=' .. whole(one.seconds) .. '}})',
            bar = '{{ItemDisplay|' .. one.bar .. '}}' ..
                '{{Sources/datarow|Item=' .. one.bar .. '|Link=Forging{{!}}Forged from Ore}}',
        } }
    end
    return T.draw(frame, { name = 'forgeTimes', notes = reader(), rows = rows, columns = {
        { id = 'ore', head = 'Ore' }, { id = 'time', head = 'Time' }, { id = 'bar', head = 'Bar' } } })
end

-- What an oil boosts, as the oils' own descriptions word it.
local EFFECTS = { SpeedForge = 'Forging Speed', DoubleBarsForge = 'Extra Bar Chance' }

function p.oils(frame)
    local rows = {}
    for _, one in ipairs(data.forge.oils) do
        rows[#rows + 1] = { key = one.oil, cells = {
            oil = '{{ItemDisplay|' .. one.oil .. '}}',
            boost = (EFFECTS[one.effect] or one.effect) .. ' +' .. T.amount(one.boost) .. '%',
            consumed = T.amount(one.consumed) .. '%',
        } }
    end
    return T.draw(frame, { name = 'oils', notes = reader(), rows = rows, columns = {
        { id = 'oil', head = 'Oil' }, { id = 'boost', head = 'Boost' }, { id = 'consumed', head = 'Consumption Chance' } } })
end

return p