-- Draws the Dungeons page's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Dungeons/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.ranks  every Dungeon rank's icon, ten to a row
-- p.party  the effective drop rate by party size
-- p.traits each trait set, its rank and its traits
-- p.shop   one group of the Flurbo shop: group=keychains, talents or gear
-- p.enhancers every enhancer stat and its range, by tier

local data = mw.loadJsonData('Module:Dungeons/data.json')
local T = require('Module:GameTable')

local p = {}

-- The game ships ranks 72 to 79 with the same picture as rank 71, byte for
-- byte; the wiki holds it once, as Dung_Rank71.
local SAME = { Dung_Rank72 = 'Dung_Rank71', Dung_Rank73 = 'Dung_Rank71', Dung_Rank74 = 'Dung_Rank71',
    Dung_Rank75 = 'Dung_Rank71', Dung_Rank76 = 'Dung_Rank71', Dung_Rank77 = 'Dung_Rank71',
    Dung_Rank78 = 'Dung_Rank71', Dung_Rank79 = 'Dung_Rank71' }

-- Every rank the game ships an icon for, ten to a row: the row's heading is
-- its tens, the column's its units, so rank 23 is in row 20, column 3.
function p.ranks(frame)
    local icons, most = {}, 0
    for _, one in ipairs(data.ranks) do
        icons[one.rank] = SAME[one.icon] or one.icon
        most = math.max(most, one.rank)
    end
    local columns = { { id = 'tens', head = '+' } }
    for units = 0, 9 do columns[#columns + 1] = { id = 'u' .. units, head = tostring(units) } end
    local rows = {}
    for tens = 0, most, 10 do
        local cells = { tens = "'''" .. tostring(tens) .. "'''" }
        for units = 0, 9 do
            local icon = icons[tens + units]
            cells['u' .. units] = icon and ('{{Icons|' .. icon .. '|20}}') or ''
        end
        rows[#rows + 1] = { key = tens, cells = cells }
    end
    -- A grid read by its row and column headings: it stays a table.
    return T.draw(frame, { name = 'ranks', form = 'table', columns = columns, rows = rows })
end

local T = require('Module:GameTable')

local notes
local function reader()
    notes = notes or T.notes('Data:Dungeons Notes')
    return notes
end

-- The effective drop rate of a party: each member's multiplier times the members.
function p.party(frame)
    local rows = {}
    for _, one in ipairs(data.party) do
        rows[#rows + 1] = { key = one.size, cells = {
            size = string.format('%d', one.size), rate = string.format('%.4f', one.size * one.multiplier):gsub('%.?0+$', ''),
        } }
    end
    return T.draw(frame, { name = 'party', form = 'table', rows = rows,
        columns = { { id = 'size', head = 'Number of people' }, { id = 'rate', head = 'Effective droprate' } } })
end

-- Each trait set, the rank it opens at and its traits, each with its picture,
-- numbered across every set in the game's order.
function p.traits(frame)
    local rows, number = {}, 0
    for _, one in ipairs(data.traits) do
        local lines = {}
        for _, trait in ipairs(one.traits) do
            number = number + 1
            lines[#lines + 1] = '[[File:Dungeon Trait ' .. string.format('%d', number) .. '.png]] ' .. trait
        end
        rows[#rows + 1] = { key = one.set, cells = {
            set = one.set, rank = string.format('%d', one.rank), description = table.concat(lines, '<br>'),
        } }
    end
    return T.draw(frame, { name = 'traits', notes = reader(), form = 'table', rows = rows, columns = {
        { id = 'set', head = 'Set' }, { id = 'rank', head = 'Rank Req.' }, { id = 'description', head = 'Description' } } })
end

-- The shop's groups, by the start of an item's id. A price is exact, so it is
-- written in full.
local GROUPS = { keychains = '^Key', talents = '^TalentBook', gear = '^Equipment' }
local COST = '[[File:Dungeon Credits Flurbo Edition.png|24px|link=]] Cost'

local function shown(one)
    if one.id:find('^TalentBook') then
        return '{{TalentIcon|' .. one.name:gsub(' Talent$', '') .. '|Special Talents|y}}'
    elseif one.id:find('^Equipment') then
        return '{{ItemDisplay|' .. one.item .. '}}'
    end
    return one.name
end

-- One group of the Flurbo shop (group=keychains, talents or gear): each item,
-- its description and cost, and, but for the keychains, what opens it.
function p.shop(frame)
    local group = frame.args.group or 'keychains'
    local pattern = GROUPS[group]
    if not pattern then
        return '<span class="error">Module:Dungeons: group=' .. mw.text.nowiki(group) .. ' is not keychains, talents or gear</span>'
    end
    local rows, previous = {}, nil
    for at, one in ipairs(data.shop) do
        if one.id:find(pattern) then
            rows[#rows + 1] = { key = string.format('%d', at), cells = {
                item = shown(one), description = one.description, cost = mw.getContentLanguage():formatNum(one.cost),
                unlock = (one.afterPrevious and previous) and ('Buy ' .. previous) or 'None',
            } }
            previous = one.name
        end
    end
    local columns = { { id = 'item', head = 'Item' }, { id = 'description', head = 'Description' }, { id = 'cost', head = COST } }
    if group ~= 'keychains' then columns[#columns + 1] = { id = 'unlock', head = 'Unlock Req' } end
    return T.draw(frame, { name = group, notes = reader(), form = 'table', rows = rows, columns = columns })
end

-- Each enhancer stat, under its tier's picture and the wiki's name for the tier.
function p.enhancers(frame)
    local rows = {}
    for _, one in ipairs(data.enhancers) do
        local tier = string.format('%d', one.tier)
        local typed = (reader().get('enhancerTypes', tier) or {}).name or ('Enhancer ' .. tier)
        local effect = T.name(mw.text.trim((one.effect:gsub('^%%', ''))))
        rows[#rows + 1] = { key = tier .. ' ' .. one.effect, cells = {
            icon = '[[File:DungEnhancer' .. tier .. '.png|34px]]', type = typed,
            bonus = T.amount(one.range[1]) .. '-' .. T.amount(one.range[2]) .. '% ' .. effect,
        } }
    end
    return T.draw(frame, { name = 'enhancers', form = 'table', rows = rows, columns = {
        { id = 'icon', head = 'Icon' }, { id = 'type', head = 'Type' }, { id = 'bonus', head = 'Bonus' } } })
end

local T = require('Module:GameTable')

local notes
local function reader()
    notes = notes or T.notes('Data:Dungeons Notes')
    return notes
end

-- The effective drop rate of a party: each member's multiplier times the members.
function p.party(frame)
    local rows = {}
    for _, one in ipairs(data.party) do
        rows[#rows + 1] = { key = one.size, cells = {
            size = string.format('%d', one.size), rate = string.format('%.4f', one.size * one.multiplier):gsub('%.?0+$', ''),
        } }
    end
    return T.draw(frame, { name = 'party', form = 'table', rows = rows,
        columns = { { id = 'size', head = 'Number of people' }, { id = 'rate', head = 'Effective droprate' } } })
end

-- Each trait set, the rank it opens at and its traits, each with its picture,
-- numbered across every set in the game's order.
function p.traits(frame)
    local rows, number = {}, 0
    for _, one in ipairs(data.traits) do
        local lines = {}
        for _, trait in ipairs(one.traits) do
            number = number + 1
            lines[#lines + 1] = '[[File:Dungeon Trait ' .. string.format('%d', number) .. '.png]] ' .. trait
        end
        rows[#rows + 1] = { key = one.set, cells = {
            set = one.set, rank = string.format('%d', one.rank), description = table.concat(lines, '<br>'),
        } }
    end
    return T.draw(frame, { name = 'traits', notes = reader(), form = 'table', rows = rows, columns = {
        { id = 'set', head = 'Set' }, { id = 'rank', head = 'Rank Req.' }, { id = 'description', head = 'Description' } } })
end

-- The shop's groups, by the start of an item's id. A price is exact, so it is
-- written in full.
local GROUPS = { keychains = '^Key', talents = '^TalentBook', gear = '^Equipment' }
local COST = '[[File:Dungeon Credits Flurbo Edition.png|24px|link=]] Cost'

local function shown(one)
    if one.id:find('^TalentBook') then
        return '{{TalentIcon|' .. one.name:gsub(' Talent$', '') .. '|Special Talents|y}}'
    elseif one.id:find('^Equipment') then
        return '{{ItemDisplay|' .. one.item .. '}}'
    end
    return one.name
end

-- One group of the Flurbo shop (group=keychains, talents or gear): each item,
-- its description and cost, and, but for the keychains, what opens it.
function p.shop(frame)
    local group = frame.args.group or 'keychains'
    local pattern = GROUPS[group]
    if not pattern then
        return '<span class="error">Module:Dungeons: group=' .. mw.text.nowiki(group) .. ' is not keychains, talents or gear</span>'
    end
    local rows, previous = {}, nil
    for at, one in ipairs(data.shop) do
        if one.id:find(pattern) then
            rows[#rows + 1] = { key = string.format('%d', at), cells = {
                item = shown(one), description = one.description, cost = mw.getContentLanguage():formatNum(one.cost),
                unlock = (one.afterPrevious and previous) and ('Buy ' .. previous) or 'None',
            } }
            previous = one.name
        end
    end
    local columns = { { id = 'item', head = 'Item' }, { id = 'description', head = 'Description' }, { id = 'cost', head = COST } }
    if group ~= 'keychains' then columns[#columns + 1] = { id = 'unlock', head = 'Unlock Req' } end
    return T.draw(frame, { name = group, notes = reader(), form = 'table', rows = rows, columns = columns })
end

-- Each enhancer stat, under its tier's picture and the wiki's name for the tier.
function p.enhancers(frame)
    local rows = {}
    for _, one in ipairs(data.enhancers) do
        local tier = string.format('%d', one.tier)
        local typed = (reader().get('enhancerTypes', tier) or {}).name or ('Enhancer ' .. tier)
        local effect = T.name(mw.text.trim((one.effect:gsub('^%%', ''))))
        rows[#rows + 1] = { key = tier .. ' ' .. one.effect, cells = {
            icon = '[[File:DungEnhancer' .. tier .. '.png|34px]]', type = typed,
            bonus = T.amount(one.range[1]) .. '-' .. T.amount(one.range[2]) .. '% ' .. effect,
        } }
    end
    return T.draw(frame, { name = 'enhancers', form = 'table', rows = rows, columns = {
        { id = 'icon', head = 'Icon' }, { id = 'type', head = 'Type' }, { id = 'bonus', head = 'Bonus' } } })
end

return p