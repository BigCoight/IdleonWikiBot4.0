-- Draws the Laboratory's mainframe nodes, jewels and chips from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Laboratory/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Laboratory Notes (see Template:TableNote).
--
-- p.nodes   every node on the mainframe from the start: picture, name, effect
-- p.jewels  every jewel: picture, name, effect (its value, then with the node
--           that multiplies jewels connected), Jewel Spinner cost, next week on sale
-- p.chips   every chip: picture, name, effect, Chip Repository cost, next week on sale

local data = mw.loadJsonData('Module:Laboratory/data.json')
local T = require('Module:GameTable')

local p = {}

function p.nodes(frame)
    local rows = {}
    for _, one in ipairs(data.nodes) do
        rows[#rows + 1] = {
            key = one.name,
            -- Other pages link to a node by this anchor (Laboratory#Animal_Farm).
            attrs = { image = 'id="' .. mw.uri.anchorEncode(one.name) .. '"' },
            cells = {
                image = '[[File:' .. one.name .. ' Lab Bonus.png|link=]]',
                name = '<b>' .. one.name .. '</b>',
                effect = T.text(T.withoutTotals(one.text)),
            },
        }
    end
    return T.draw(frame, { name = 'nodes', notes = T.notes('Data:Laboratory Notes'), class = 'wikitable mw-collapsible',
        columns = { { id = 'image', head = 'Image ' }, { id = 'name', head = 'Name' }, { id = 'effect', head = ' Effect' } },
        rows = rows })
end

local function figure(value)
    return string.format('%.10g', value)
end

-- A spice is named after the territory that forages it: the data names the
-- territory's fight, and the territory's name is the wiki's, on Data:Breeding
-- Notes.
local breedingNotes
local function spice(number, fight)
    breedingNotes = breedingNotes or T.notes('Data:Breeding Notes')
    local named = fight and (breedingNotes.get('territories', fight) or {}).territory
    return named and ('{{Spice|' .. named .. '}}') or ('Spice ' .. figure(number + 1))
end

-- A meal the game renamed is drawn by its note on Data:Cooking Notes, as the
-- Cooking page's tables draw it.
local cookingNotes
local function meal(name)
    cookingNotes = cookingNotes or T.notes('Data:Cooking Notes')
    local note = cookingNotes.get('meals', name)
    return (note and note.name) or ('{{Icons|' .. name .. '|text=' .. name .. '|32|Cooking#Meals}}')
end

local function cost(one)
    return '{{ItemDisplay|' .. one.item .. '}} x' .. T.amount(one.itemAmount) ..
        '<br>' .. meal(one.meal) .. ' x' .. T.amount(one.mealAmount) ..
        '<br>' .. spice(one.spice, one.spiceTerritory) .. ' x' .. T.amount(one.spiceAmount)
end

-- A jewel's effect with both its values where the game writes one: "}x" is
-- "(1.5x/2.25x)", "{%" is "(40%/60%)", and "1.}x" (a multiplier written as its
-- hundredths) is "(1.10x/1.15x)". The player's running total is left out.
local function both(text, value, withNode)
    local said = T.withoutTotals(text):gsub('1%.([{}])x', function()
        return '(' .. string.format('%.2f', 1 + value / 100) .. 'x/' .. string.format('%.2f', 1 + withNode / 100) .. 'x)'
    end)
    said = said:gsub('([{}])([x%%]?)', function(_, unit)
        return '(' .. figure(value) .. unit .. '/' .. figure(withNode) .. unit .. ')'
    end)
    return T.text(said)
end

local function rows(list, picture, effect)
    local out = {}
    for _, one in ipairs(list) do
        out[#out + 1] = { key = one.name, attrs = { picture = 'id="' .. one.name .. '"' }, cells = {
            picture = '{{Icons|' .. picture .. one.name .. '}}',
            name = '<b>' .. one.name .. '</b>',
            effect = effect(one),
            cost = cost(one.cost),
            next = '{{#invoke:Lab Rotation|when|' .. one.name .. '}}',
        } }
    end
    return out
end

function p.jewels(frame)
    return T.draw(frame, { name = 'jewels', notes = T.notes('Data:Laboratory Notes'), class = 'wikitable mw-collapsible',
        caption = 'Jewel Table',
        rows = rows(data.jewels, 'Console Jewel ', function(one) return both(one.text, one.value, one.withNode) end),
        columns = { { id = 'picture', head = 'Image' }, { id = 'name', head = "style='width: 20%;' |Name" },
            { id = 'effect', head = 'Effect (Base/' .. data.nodeForJewels .. ' Node)' },
            { id = 'cost', head = "style='width: 23%;' |Jewel Spinner Cost" }, { id = 'next', head = 'Next Available' } } })
end

function p.chips(frame)
    local notes = T.notes('Data:Laboratory Notes')
    -- The notes' `after` is a line under the game's text.
    local function effect(one)
        local after = (notes.get('chips', one.name) or {}).after
        return T.text(one.text, T.base(one.value)) .. ((after and after ~= '') and ('<br>' .. after) or '')
    end
    return T.draw(frame, { name = 'chips', notes = notes, class = 'wikitable mw-collapsible',
        caption = 'Chip Table',
        rows = rows(data.chips, 'Lab - ', effect),
        columns = { { id = 'picture', head = 'Image' }, { id = 'name', head = "style='width: 17%;' | Name" },
            { id = 'effect', head = 'Effect' }, { id = 'cost', head = "style='width: 23%;' |Repository Cost" },
            { id = 'next', head = 'Next Available' } } })
end

return p
