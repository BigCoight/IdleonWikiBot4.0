-- Draws Worship's prayers from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Worship/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Worship Notes (see Template:TableNote).
--
-- p.prayers   every prayer: soul and unlocking wave, prayer, bonus and its range,
--             curse and its range
-- p.totems    every totem: the Worship level and charge it needs, its soul and
--             its map; its name is the notes' (the game draws it in a picture)
-- p.towers    every tower: description, level-up materials and its two traits
-- p.ranks     every rank to the last skull, and how it multiplies health
-- p.sizes     every size, and how it multiplies health

local data = mw.loadJsonData('Module:Worship/data.json')
local T = require('Module:GameTable')

local p = {}

-- A prayer's value at level L is its level-1 value times max(1, 1 + (L - 1) / 10)
-- (the game's rule). The range runs from level 1 to the prayer's highest level.
local function range(value, maxLevel)
    local top = value * math.max(1, 1 + (maxLevel - 1) / 10)
    return string.format('%.10g', value) .. ' - ' .. string.format('%.10g', top)
end

-- A prayer's value as its curve, in the per-level braces: its level-1 value, and
-- a tenth of it for each level past the first.
--
-- Module:PerLevel's fill, counted from level 1, so the row's level box computes it.
local function perLevel(value)
    if not value then return 'X' end
    return "'''" .. require('Module:PerLevel').text({ kind = 'add', per = value / 10, base = value, offset = -1 }) .. "'''"
end

function p.prayers(frame)
    local rows = {}
    for _, one in ipairs(data.prayers) do
        local anchor = 'Prayers#' .. one.name
        -- A prayer is held at level 1 or more: its box starts there.
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, minLevel = 1, cells = {
            wave = '{{Icons|' .. one.soul .. '}} ' .. string.format('%.0f', one.wave),
            prayer = '[[File:' .. one.name .. '.png|30px|link=' .. anchor .. ']] [[' .. anchor .. '|' .. one.name .. ']]',
            bonus = T.text(one.bonus, { ['{'] = perLevel(one.bonusValue) }),
            bonusRange = one.bonus:find('{', 1, true) and range(one.bonusValue, one.maxLevel) or '&mdash;',
            curse = T.text(one.curse, { ['{'] = perLevel(one.curseValue) }),
            -- A bonus or curse with no value to fill has no range.
            curseRange = one.curse:find('{', 1, true) and range(one.curseValue, one.maxLevel) or '&mdash;',
        } }
    end
    return T.draw(frame, { name = 'prayers', notes = T.notes('Data:Worship Notes'), caption = 'Prayers',
        columns = { { id = 'wave', head = 'Wave Unlocked' }, { id = 'prayer', head = 'Prayer' },
            { id = 'bonus', head = 'Bonus' }, { id = 'bonusRange', head = 'Range' },
            { id = 'curse', head = 'Curse' }, { id = 'curseRange', head = 'Range' } }, rows = rows })
end

function p.totems(frame)
    local notes = T.notes('Data:Worship Notes')
    local rows = {}
    for at, one in ipairs(data.totems) do
        local named = (notes.get('totems', at) or {}).totem
        rows[#rows + 1] = { key = at, cells = {
            name = named or ('Totem ' .. at),
            image = named and ('[[File:' .. named .. '_Totem.gif]]') or '',
            level = string.format('%d', one.level),
            charge = string.format('%d', one.charge),
            soul = '{{ItemDisplay|' .. one.soul .. '}}',
            area = T.area(one.area),
        } }
    end
    return T.draw(frame, { name = 'totems', notes = notes, caption = 'Totems', rows = rows, columns = {
        { id = 'name', head = 'Name' }, { id = 'image', head = 'Img' }, { id = 'level', head = 'Skill Req', align = 'center' },
        { id = 'charge', head = 'Charge Req', align = 'center' }, { id = 'soul', head = 'Reward', align = 'center' },
        { id = 'area', head = 'Area', align = 'center' } } })
end

function p.towers(frame)
    local rows = {}
    for _, one in ipairs(data.towers) do
        local materials, traits = {}, {}
        for _, item in ipairs(one.materials) do materials[#materials + 1] = '{{ItemDisplay|' .. item .. '}}' end
        for _, trait in ipairs(one.traits) do
            traits[#traits + 1] = T.text(trait.text, { ['{'] = string.format('%.10g', trait.value) })
        end
        rows[#rows + 1] = { key = one.name, cells = {
            name = one.name,
            image = '[[File:' .. one.name .. '.png]]',
            text = T.text(one.text),
            materials = table.concat(materials, '<br>'),
            traits = table.concat(traits, '<br>'),
        } }
    end
    return T.draw(frame, { name = 'towers', notes = T.notes('Data:Worship Notes'), caption = 'Towers', rows = rows,
        columns = { { id = 'name', head = ' ' }, { id = 'image', head = ' ' }, { id = 'text', head = 'Description' },
            { id = 'materials', head = 'Base Cost' }, { id = 'traits', head = 'Traits' } } })
end

local function times(value)
    return 'x' .. T.amount(value)
end

function p.ranks(frame)
    local rows = {}
    for _, one in ipairs(data.ranks) do
        rows[#rows + 1] = { key = one.number, cells = {
            name = 'Rank ' .. string.format('%d', one.number),
            skull = '[[File:Status Skull' .. string.format('%d', one.number) .. '.png|45px|link=]]',
            health = times(one.health),
        } }
    end
    return T.draw(frame, { name = 'ranks', notes = T.notes('Data:Worship Notes'), style = 'text-align: center;',
        rows = rows, columns = { { id = 'name', head = 'Ranks' }, { id = 'skull', head = 'Skulls' },
            { id = 'health', head = 'Health Scaling' } } })
end

function p.sizes(frame)
    local rows = {}
    for _, one in ipairs(data.sizes) do
        rows[#rows + 1] = { key = one.name, cells = { name = one.name, health = times(one.health) } }
    end
    return T.draw(frame, { name = 'sizes', notes = T.notes('Data:Worship Notes'), style = 'text-align: center; width:100%;',
        rows = rows, columns = { { id = 'name', head = 'Size' }, { id = 'speed', head = 'Speed' },
            { id = 'health', head = 'Health' }, { id = 'notes', head = 'Notes' } } })
end

return p
