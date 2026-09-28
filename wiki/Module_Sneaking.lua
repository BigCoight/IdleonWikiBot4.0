-- Draws Sneaking's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Sneaking/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Sneaking Notes (see Template:TableNote).
--
-- p.untie      the floor each character's Ninja Twin starts on
-- p.upgrades   the Ninja Knowledge upgrades: picture and name, bonus, cost
-- p.emporium   the Jade Emporium, in the Emporium's order: name, text, price, notes
-- p.scientist  the Emporium's Science upgrades, for Farming's Scientist Blobulyte
-- p.helmets    helmets: name, drop chance per floor, floors
-- p.weapons    nunchaku, kunai and gloves in their groups: name, base, drop, floor
-- p.charms     charms: name, bonus, drop chance, floor

local data = mw.loadJsonData('Module:Sneaking/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Sneaking Notes')
    return notes
end

local function whole(value)
    return string.format('%.0f', value)
end

-- An item's chance on each floor that drops it, and the floors.
local function drops(list)
    local count = 0
    for _ in ipairs(list) do count = count + 1 end
    if count == 0 then return '', '' end
    if count == 1 then
        return T.chance(list[1].chance), 'Floor #' .. whole(list[1].floor)
    end
    local chances, floors = {}, {}
    for _, one in ipairs(list) do
        chances[#chances + 1] = 'Floor #' .. whole(one.floor) .. ': ' .. T.chance(one.chance)
        floors[#floors + 1] = '#' .. whole(one.floor)
    end
    return table.concat(chances, '<br>'), 'Floors ' .. table.concat(floors, ', ')
end

local function icon(name, prefix)
    return '{{Icons|' .. (prefix or '') .. name .. '|text=' .. name .. '}}'
end

function p.untie(frame)
    local rows = {}
    for _, one in ipairs(data.twins) do
        -- The first character starts untied on the first floor.
        if one.slot > 0 then
            local character = whole(one.slot + 1)
            rows[#rows + 1] = { key = character, cells = { character = character, floor = whole(one.startFloor + 1) } }
        end
    end
    return T.draw(frame, { name = 'untie', notes = reader(),
        columns = { { id = 'character', head = 'Character ' }, { id = 'floor', head = 'Floor' } }, rows = rows })
end

function p.upgrades(frame)
    local rows = {}
    for _, one in ipairs(data.upgrades) do
        rows[#rows + 1] = { key = one.name, cells = {
            upgrade = '[[File:' .. one.name .. '.png|link=]]<br>' .. one.name,
            bonus = T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }),
            cost = "'''Base Cost:''' " .. T.amount(one.costBase) .. "<br>'''Increment:''' " ..
                string.format('%.10g', one.costExponent) .. 'x',
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = reader(), class = 'wikitable mw-collapsible',
        columns = { { id = 'upgrade', head = 'Upgrade' }, { id = 'bonus', head = 'Bonus' },
            { id = 'cost', head = '{{Icons|Jade Coin|24px}} Cost' } }, rows = rows })
end

function p.emporium(frame)
    local rows = {}
    for _, one in ipairs(data.emporium) do
        rows[#rows + 1] = {
            key = one.name,
            attrs = { bonus = 'id="' .. mw.uri.anchorEncode(one.name) .. '" style="text-align:center;"' },
            cells = {
                bonus = '[[File:Emporium ' .. one.name .. '.png|link=]]<br><b>' .. one.name .. '</b>',
                description = T.text(one.text), price = '', note = '',
            },
        }
    end
    return T.draw(frame, { name = 'emporium', notes = reader(), class = 'wikitable mw-collapsible mw-collapsed',
        columns = { { id = 'bonus', head = 'Bonus' }, { id = 'description', head = 'Description' },
            { id = 'price', head = 'Price' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

function p.scientist(frame)
    local rows = {}
    for _, one in ipairs(data.emporium) do
        if one.name:find('Science', 1, true) then
            rows[#rows + 1] = { key = one.name, cells = {
                image = '[[File:Emporium ' .. one.name .. '.png|link=]]', name = one.name, bonus = T.text(one.text),
            } }
        end
    end
    return T.draw(frame, { name = 'scientist', notes = reader(),
        columns = { { id = 'image', head = 'Image ' }, { id = 'name', head = 'Name ' }, { id = 'bonus', head = ' Bonus' } },
        rows = rows })
end

function p.helmets(frame)
    local rows = {}
    for _, one in ipairs(data.hats) do
        local chance, source = drops(one.drops)
        rows[#rows + 1] = { key = one.name, cells = { name = icon(one.name), drop = chance, source = source } }
    end
    return T.draw(frame, { name = 'helmets', notes = reader(), class = 'wikitable sortable mw-collapsible',
        columns = { { id = 'name', head = 'Name' }, { id = 'drop', head = 'Drop Rate' }, { id = 'source', head = 'Source' } },
        rows = rows })
end

-- The game's hand item kinds, in the order the wiki lists them, with the wiki's
-- titles: 1 the nunchaku, 2 the kunai, 0 the gloves.
local GROUPS = {
    { kind = 1, title = 'Nunchaku', base = 'Base Dmg' },
    { kind = 2, title = 'Kunai', base = 'Base Rate' },
    { kind = 0, title = 'Gloves', base = 'Base Rate' },
}

function p.weapons(frame)
    local rows = {}
    for _, group in ipairs(GROUPS) do
        rows[#rows + 1] = { raw = "!style='text-align: center' colspan='4'|" .. group.title ..
            '\n|-\n!Item!!' .. group.base .. '!!Drop Rate!!Source' }
        for _, one in ipairs(data.hands) do
            if one.hand == group.kind then
                local chance, source = drops(one.drops)
                rows[#rows + 1] = { key = one.name, cells = {
                    item = icon(one.name), base = T.amount(one.base), drop = chance, source = source,
                } }
            end
        end
    end
    return T.draw(frame, { name = 'weapons', notes = reader(), class = 'wikitable mw-collapsible', head = false,
        columns = { { id = 'item' }, { id = 'base' }, { id = 'drop' }, { id = 'source' } }, rows = rows })
end

function p.charms(frame)
    local rows = {}
    for _, one in ipairs(data.charms) do
        local chance, source = drops(one.drops)
        rows[#rows + 1] = { key = one.name, cells = {
            item = icon(one.name, 'Charm '), description = T.text(one.text), drop = chance, source = source,
        } }
    end
    return T.draw(frame, { name = 'charms', notes = reader(), class = 'wikitable mw-collapsible',
        columns = { { id = 'item', head = 'Item' }, { id = 'description', head = 'Description' },
            { id = 'drop', head = 'Drop Rate' }, { id = 'source', head = 'Source' } }, rows = rows })
end

return p
