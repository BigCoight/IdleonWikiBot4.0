-- Draws the Coral Reef's corals from the data IdleonWikiBot publishes.
--
-- The data lives at Module:CoralReef/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation. The wiki's own facts
-- (the corals' names: the game draws corals only as pictures) live on
-- Data:Coral Reef Notes (see Template:TableNote).
--
-- The fish, Coral Kid and Dancing Coral tables are declared on the data page
-- and drawn by Module:GameTable (#invoke:GameTable|table|CoralReef|<table>).
-- This stays here, a table being drawn inside each of its cells:
-- p.corals  the reef's corals: coral, bonus (Pillar's and Anemone's level lists
--           folded inside it), most levels, first cost, cost growth, the next
--           level's cost at the coral's level box

local data = mw.loadJsonData('Module:CoralReef/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Coral Reef Notes')
    return notes
end

local function figure(value)
    return string.format('%.10g', value)
end

-- Coral i is drawn as the reef's picture of it: the wiki's file of it, by i.
local CORAL_FILES = { [0] = 'Brain Coral.png', [2] = 'Anemone Coral.png', [3] = 'Pillar Coral.png',
    [4] = 'Paragorgia Coral.png' }

-- A coral's levels and what each unlocks, folded into its Bonus cell.
-- A table inside a coral's bonus: a table at every width, never cards in a card.
local function levelList(frame, one)
    local pillar = one.levels[1] and one.levels[1].upgrade ~= nil
    local rows = {}
    for _, level in ipairs(one.levels) do
        local cell = pillar
            and ('[[File:' .. level.upgrade .. '.png|link=]] [[Sneaking|' .. level.upgrade .. ']]')
            or T.text(level.bonus)
        rows[#rows + 1] = { key = level.level, cells = { level = level.level, upgrade = cell } }
    end
    return T.draw(frame, { name = 'levels', form = 'table', title = false,
        class = 'wikitable mw-collapsible mw-collapsed', rows = rows, columns = {
            { id = 'level', head = 'Level' }, { id = 'upgrade', head = pillar and 'Upgrade Unlocked' or 'Upgrade' } } })
end

-- The coral's costs at the level in its row's box, from the bot's formula
-- (base x growth^level, the game's ReefCost): the next level, spent and to max.
-- Before a level is typed it is the first level's cost.
local function nextCost(one)
    local first = "Next level: '''" .. T.amount(math.ceil(one.costBase)) .. "'''"
    if not one.costFormula then return first end
    return T.costs({ formula = one.costFormula, max = one.maxLevel, today = first })
end

function p.corals(frame)
    local rows = {}
    for _, one in ipairs(data.corals) do
        local key = tostring(one.index)
        -- The coral's name is the wiki's, the fish table's coralName note.
        local named = reader().get('fish', key) or {}
        local name = named.coralName and named.coralName ~= '' and named.coralName or ('Coral ' .. key)
        -- Each mark the screen fills, as a curve of the coral's level.
        local fill = {}
        for mark, curve in pairs(one.fills or {}) do fill[mark] = PerLevel.text(curve) end
        local bonus = T.text(one.text, fill)
        if one.levels then bonus = bonus .. '<br/>\n' .. levelList(frame, one) .. '\n' end
        rows[#rows + 1] = { key = key, cells = {
            coral = (CORAL_FILES[one.index] and ('[[File:' .. CORAL_FILES[one.index] .. '|link=|40px]] ') or '') .. name,
            bonus = bonus, max = figure(one.maxLevel), cost = figure(one.costBase),
            growth = figure(one.costGrowth), costs = nextCost(one),
        }, maxLevel = one.maxLevel }
    end
    return T.draw(frame, { name = 'corals', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'coral', head = 'Coral' }, { id = 'bonus', head = 'Bonus' },
            { id = 'max', head = 'Max Level' }, { id = 'cost', head = 'Initial cost' },
            { id = 'growth', head = 'Cost increase multi' }, { id = 'costs', head = 'Level Cost' } },
        rows = rows })
end

return p