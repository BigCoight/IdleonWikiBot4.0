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
-- p.levels  every meal level as a plate on a board: the level, its plate and the
--           plate's name (the wiki's, on Data:Cooking Notes), the meals the level
--           costs and the total since level 1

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

-- One combination's three cells, under `prefix`: the fire it needs, its
-- chance, its spices.
local function combo(cells, prefix, one)
    if one == nil then return end
    local spices = {}
    for _, index in ipairs(one.spices) do spices[#spices + 1] = spice(index) end
    cells[prefix .. 'Fire'] = T.amount(one.fire)
    cells[prefix .. 'Luck'] = T.chance(one.chance)
    cells[prefix .. 'Spices'] = table.concat(spices, '<br/>')
end

-- Every meal a table can unlock and three spice combinations for it, from the
-- game's own rule: the highest chance, the lowest fire, and the earliest spices.
-- A chance is the table's roll before its luck and fire levels: the game rolls
-- the possible meals from the last down, the first success winning.
function p.recipes(frame)
    local meals = T.notes('Data:Cooking Notes')
    local columns, rows = { { id = 'meal', head = 'Meal Name' } }, {}
    for _, prefix in ipairs({ 'luck', 'fire', 'earliest' }) do
        columns[#columns + 1] = { id = prefix .. 'Fire', head = 'Fire Requirement' }
        columns[#columns + 1] = { id = prefix .. 'Luck', head = 'Luck' }
        columns[#columns + 1] = { id = prefix .. 'Spices', head = 'Spice Combo' }
    end
    -- The two heading rows: each combination's three columns under its name.
    rows[1] = { raw = "! rowspan='2' | Meal Name !! colspan='3' | Best recipe by Luck " ..
        "!! colspan='3' | Best recipe by Fire Time !! colspan='3' | Recipe for the Earliest Chance" }
    local three = 'Fire Requirement !! Luck !! Spice Combo'
    rows[2] = { raw = '! ' .. three .. ' !! ' .. three .. ' !! ' .. three }
    for _, one in ipairs(data.recipes) do
        local meal = data.meals[one.meal + 1]
        local name = meal and meal.name or ('Meal ' .. tostring(one.meal))
        -- A meal the game renamed is drawn by its Meals note, as the Meals table draws it.
        local note = meals.get('meals', name)
        local cells = { meal = (note and note.name) or ('{{Icons|' .. name .. '|text=' .. name .. '}}') }
        combo(cells, 'luck', one.luck)
        combo(cells, 'fire', one.fire)
        combo(cells, 'earliest', one.earliest)
        rows[#rows + 1] = { key = name, cells = cells }
    end
    -- Three combinations side by side, compared across: it stays a table.
    return T.draw(frame, { name = 'recipes', form = 'table', class = 'wikitable mw-collapsible mw-uncollapsed',
        head = false, columns = columns, rows = rows })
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
    local rows, before = {}, nil
    for _, one in ipairs(data.ribbons) do
        local rank = tostring(one.rank)
        rows[#rows + 1] = { key = rank, cells = {
            rank = '[[File:Ribbon Rank ' .. rank .. '.png|link=]]<br>Rank ' .. rank,
            base = times(one.base),
            step = before and times(one.base / before) or '',
            ones = one.rank > 1 and mw.language.getContentLanguage():formatNum(one.rankOnes) or '',
            emperor = times(one.emperor), equinox = times(one.equinox), both = times(one.both), all = times(one.all),
        } }
        before = one.base
    end
    -- Multipliers read down by rank: it stays a table.
    return T.draw(frame, { name = 'ribbons', form = 'table', class = 'wikitable mw-collapsible mw-collapsed',
        style = 'width:100%; table-layout:fixed; text-align:center', caption = 'Ribbon Multipliers By Rank',
        columns = {
            { id = 'rank', head = 'Rank' }, { id = 'base', head = 'Multiplier' },
            { id = 'step', head = 'Bonus Compared to Rank Before' }, { id = 'ones', head = 'Rank 1 Ribbons Required' },
            { id = 'emperor', head = head('With Emperor Set', said.emperor) },
            { id = 'equinox', head = head('With Equinox', said.equinox) },
            { id = 'both', head = 'With Emperor Set and Equinox' },
            { id = 'all', head = head('With all three', said.jelly) },
        }, rows = rows })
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

--- columns=, caption=: a card per meal level, ten to a row. Level 1 is where a
--- meal starts and costs nothing; the plate is picture CookingPlate<level - 1>.
--- A plate's name is the wiki's, from Data:Cooking Notes (table `plates`, row =
--- the plate's number); a plate without one shows its level and picture only.
function p.levels(frame)
    local notes = T.notes('Data:Cooking Notes')
    local columns = tonumber(frame.args.columns) or 10
    local steps = { { level = 0 } }
    for _, one in ipairs(data.mealLevels) do steps[#steps + 1] = one end
    local cards = {}
    for at, one in ipairs(steps) do
        local plate = at - 1
        local name = (notes.get('plates', tostring(plate)) or {}).name
        local lines = { '[[File:CookingPlate' .. tostring(plate) .. '.png|link=]]', "'''Lvl " .. tostring(at) .. "'''" }
        if name and name ~= '' then lines[#lines + 1] = name end
        lines[#lines + 1] = '{{Tooltip|Cost for this level.|C}}: ' .. (one.cost and T.amount(one.cost) or '—')
        lines[#lines + 1] = '{{Tooltip|Total cost to this level.|T}}: ' .. (one.total and T.amount(one.total) or '—')
        cards[#cards + 1] = { row = math.floor(plate / columns), column = plate % columns, label = tostring(at),
            body = table.concat(lines, '<br>') }
    end
    -- Any meal level, from the bot's formula: the cost of reaching it and the
    -- total from level 1, as the cards list them.
    local box = data.mealLevelFormula and T.atLevel({ name = 'mealLevel', label = 'Meal LV', min = 1, outputs = {
        { label = 'Cost', formula = 'atlevel(L - 1, ' .. data.mealLevelFormula .. ')' },
        { label = 'Total', formula = 'sumlevels(1, L, ' .. data.mealLevelFormula .. ')' } } }) or ''
    local out = box .. T.cards(frame, { id = frame.args.id or 'meal-levels', caption = frame.args.caption or 'Meal Level Requirements',
        columns = columns, cards = cards })
    for _, line in ipairs(notes.problems('plates')) do out = out .. '\n' .. line end
    return out
end

return p
