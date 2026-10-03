-- Draws Cooking's meals from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Cooking/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Cooking Notes (see Template:TableNote).
--
-- p.meals   every meal: name, bonus per level, flavour text
-- p.recipes every meal a table can unlock: three best spice combinations
-- p.ribbons every ribbon rank: multiplier, alone and with each bonus
-- p.kitchens every kitchen in unlock order: its coin cost and each upgrade's spice

local data = mw.loadJsonData('Module:Cooking/data.json')
local T = require('Module:GameTable')

local p = {}

function p.meals(frame)
    local rows = {}
    for _, one in ipairs(data.meals) do
        rows[#rows + 1] = { key = one.name, cells = {
            name = '{{Icons|' .. one.name .. '|text=' .. one.name .. '}}',
            effect = T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }),
            flavour = T.text(one.flavour),
        } }
    end
    return T.draw(frame, { name = 'meals', notes = T.notes('Data:Cooking Notes'), class = 'wikitable mw-collapsible',
        columns = { { id = 'name', head = 'Name' }, { id = 'effect', head = 'Effect' },
            { id = 'flavour', head = 'Flavor Text' } }, rows = rows })
end

-- A spice by its index, as the page names it: {{Spice|<territory>}}. The game
-- names neither spice nor territory; the territory's name is the editors', on
-- Data:Breeding Notes, by the territory's battle name.
local territories
local function spice(index)
    territories = territories or T.notes('Data:Breeding Notes')
    for _, one in ipairs(data.spices) do
        if one.index == index then
            local note = territories.get('territories', one.fight)
            local name = note and note.territory or one.fight
            return '{{Spice|' .. name .. '}}'
        end
    end
    return ''
end

-- One combination's three cells: the fire it needs, its chance, its spices.
local function combo(one)
    if one == nil then return '<td></td><td></td><td></td>' end
    local spices = {}
    for _, index in ipairs(one.spices) do spices[#spices + 1] = spice(index) end
    return '<td>' .. T.amount(one.fire) .. '</td><td>' .. T.chance(one.chance) .. '</td><td>' ..
        table.concat(spices, '<br/>') .. '</td>'
end

-- Every meal a table can unlock and three spice combinations for it, from the
-- game's own rule: the highest chance, the lowest fire, and the earliest spices.
-- A chance is the table's roll before its luck and fire levels: the game rolls
-- the possible meals from the last down, the first success winning.
function p.recipes(frame)
    local out = {
        "<table class='wikitable mw-collapsible mw-uncollapsed'>",
        "<tr><th rowspan='2'>Meal Name</th><th colspan='3'>Best recipe by Luck</th>" ..
            "<th colspan='3'>Best recipe by Fire Time</th><th colspan='3'>Recipe for the Earliest Chance</th></tr>",
        '<tr>' .. string.rep('<th>Fire Requirement</th><th>Luck</th><th>Spice Combo</th>', 3) .. '</tr>',
    }
    local meals = T.notes('Data:Cooking Notes')
    for _, one in ipairs(data.recipes) do
        local meal = data.meals[one.meal + 1]
        local name = meal and meal.name or ('Meal ' .. tostring(one.meal))
        -- A meal the game renamed is drawn by its Meals note, as the Meals table draws it.
        local note = meals.get('meals', name)
        local cell = (note and note.name) or ('{{Icons|' .. name .. '|text=' .. name .. '}}')
        out[#out + 1] = '<tr><td>' .. cell .. '</td>' ..
            combo(one.luck) .. combo(one.fire) .. combo(one.earliest) .. '</tr>'
    end
    out[#out + 1] = '</table>'
    return frame:preprocess(table.concat(out, '\n'))
end

-- A multiplier as the page writes it: two decimals and an x.
local function times(value)
    return T.amount(math.floor(value * 100 + 0.5) / 100) .. 'x'
end

-- Every ribbon rank to the game's highest: the multiplier alone, the step from
-- the rank before, the rank-1 ribbons it merges from, and the multiplier with
-- each of the three bonuses the game adds (the Emperor set every 4 ranks, the
-- Equinox dream every 10, the Jelly Operator every 20).
function p.ribbons(frame)
    local said = data.ribbonBonuses or {}
    local function head(text, tip)
        if tip == nil or tip == '' then return text end
        return text .. '{{Tooltip|' .. tip .. '|*}}'
    end
    -- Eight columns of equal width, each centred: a fixed layout shares the
    -- table's width evenly, and a long heading wraps within its own column.
    local out = {
        "{|class='wikitable mw-collapsible mw-collapsed' " ..
            "style='width:100%; table-layout:fixed; text-align:center'",
        '|+Ribbon Multipliers By Rank',
        '!Rank!!Multiplier!!Bonus Compared to Rank Before!!Rank 1 Ribbons Required!!' ..
            head('With Emperor Set', said.emperor) .. '!!' .. head('With Equinox', said.equinox) .. '!!' ..
            'With Emperor Set and Equinox!!' .. head('With all three', said.jelly),
    }
    local before
    for _, one in ipairs(data.ribbons) do
        local rank = tostring(one.rank)
        out[#out + 1] = '|-'
        out[#out + 1] = '|[[File:Ribbon Rank ' .. rank .. '.png|link=]]<br>Rank ' .. rank ..
            '||' .. times(one.base) ..
            '||' .. (before and times(one.base / before) or ' ') ..
            '||' .. (one.rank > 1 and mw.language.getContentLanguage():formatNum(one.rankOnes) or ' ') ..
            '||' .. times(one.emperor) .. '||' .. times(one.equinox) ..
            '||' .. times(one.both) .. '||' .. times(one.all)
        before = one.base
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

-- A spice by the territory that forages it: the data names the territory's
-- fight, and the territory's name is the wiki's, on Data:Breeding Notes.
local breedingNotes
local function spice(index)
    breedingNotes = breedingNotes or T.notes('Data:Breeding Notes')
    local found = data.spices[index + 1]
    local named = found and (breedingNotes.get('territories', found.fight) or {}).territory
    return named and ('{{Spice|' .. named .. '}}') or ('Spice ' .. string.format('%d', index + 1))
end

function p.kitchens(frame)
    local rows = {}
    for _, one in ipairs(data.kitchens) do
        rows[#rows + 1] = { key = one.kitchen, cells = {
            order = string.format('%d', one.kitchen + 1),
            cost = one.coinCost and ('{{Coindisplay|' .. string.format('%d', one.coinCost) .. '}}') or 'Initially Unlocked',
            speed = spice(one.speed), fire = spice(one.fire), luck = spice(one.luck),
        } }
    end
    return T.draw(frame, { name = 'kitchens', form = 'table', rows = rows, columns = {
        { id = 'order', head = 'Unlock Order' }, { id = 'cost', head = 'Unlock Cost' }, { id = 'speed', head = 'Speed Upgrade' },
        { id = 'fire', head = 'Fire Upgrade' }, { id = 'luck', head = 'Luck Upgrade' } } })
end

return p