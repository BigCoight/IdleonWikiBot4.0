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
-- p.nodeInfobox  Template:NodeInfobox: one node's box. The node is the
--                one whose game name is the page's title ({{NodeInfobox}} on
--                Fearful Tunnel); a page titled otherwise gives the node's id
--                ({{NodeInfobox|Copper}} on Copper Vein, {{NodeInfobox|Bug7}} on
--                Bee Hive). Its skill, the efficiency each yield needs, EXP,
--                product, card and areas; the card is the node's in the
--                EnemyData table.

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

-- Each skill's header on a node's box: what its nodes are.
local NODE_KINDS = { Mining = 'Ore Vein Info', Choppin = 'Tree Info', Catching = 'Nest Info', Spelunking = 'Info' }

local function boxRow(label, value)
    if value == nil or value == '' then return '' end
    return '<data><label>' .. label .. '</label><default>' .. value .. '</default></data>'
end

function p.nodeInfobox(frame)
    local page = mw.title.getCurrentTitle().subpageText
    local wanted = mw.text.trim(frame.args[1] or '')
    if wanted == '' then wanted = page end
    -- The game's name first, as an item is found; the id where the page's title is the wiki's own.
    local skill, node
    for _, field in ipairs({ 'name', 'id' }) do
        for name, list in pairs(data.nodes) do
            for _, one in ipairs(list) do
                if not node and one[field] == wanted then skill, node = name, one end
            end
        end
    end
    if not node then
        return '<strong class="error">Module:Skilling: no node has the name or id "' .. mw.text.nowiki(wanted) ..
            '". A page titled otherwise than the game names its node gives the id: {{NodeInfobox|Bug7}}.</strong>'
    end
    local id = node.id
    local card = mw.ext.cargo.query('EnemyData', 'CardName,CardEffect,CardChance',
        { where = 'Id="' .. id .. '"', limit = 1 })[1] or {}
    local cardName = card.CardName and mw.text.decode(card.CardName) or nil
    local areas = {}
    for _, area in ipairs(node.areas) do areas[#areas + 1] = T.area(area) end
    local out = { '<infobox><title><default>' .. page .. '</default></title>',
        '<image><default>[[File:' .. page .. '.png]]</default></image>',
        '<header>' .. NODE_KINDS[skill] .. '</header>',
        boxRow('Skill', '{{Skillicon|' .. skill .. '|y}}'),
        '<group layout="horizontal">',
        boxRow('First Chance', T.amount(node.firstChance)), boxRow('Every Hit', T.amount(node.everyHit)),
        '</group><group layout="horizontal">',
        boxRow('2 Items', T.amount(node.twoItems)), boxRow('3 Items', T.amount(node.threeItems)),
        boxRow('4 Items', T.amount(node.fourItems)),
        '</group>',
        boxRow('Base EXP', T.amount(node.exp)),
        boxRow('Produces', '{{ItemDisplay|' .. node.product .. '|24px}}') }
    if cardName then
        out[#out + 1] = '<group><header>Card Info</header>'
        out[#out + 1] = boxRow('Card', '{{ItemDisplay|' .. cardName .. '|24px}}')
        out[#out + 1] = boxRow('Effect', card.CardEffect and mw.text.decode(card.CardEffect) or nil)
        out[#out + 1] = '<data><default>{{#invoke:ItemLookup|cardStars|' .. cardName .. '}}</default></data>'
        out[#out + 1] = boxRow('Category', '{{#invoke:ItemLookup|card|' .. cardName .. '|Category}}')
        if card.CardChance then out[#out + 1] = boxRow('Dropchance', '{{Chancedisplay|' .. card.CardChance .. '}}') end
        out[#out + 1] = '</group>'
    end
    out[#out + 1] = '<header>Location</header>'
    out[#out + 1] = boxRow('Area', #areas > 0 and table.concat(areas, '<br>') or 'Unknown')
    out[#out + 1] = '</infobox>'
    if mw.title.getCurrentTitle().namespace == 0 then out[#out + 1] = '[[Category:' .. skill .. ']]' end
    return frame:preprocess(table.concat(out))
end

return p
