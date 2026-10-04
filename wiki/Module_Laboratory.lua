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
-- p.board   the mainframe board: every node and jewel at its place, named on
--           hover and linking to its row, with the fixed connection ranges and
--           the ring the screen draws

local data = mw.loadJsonData('Module:Laboratory/data.json')
local T = require('Module:GameTable')

local p = {}

function p.nodes(frame)
    local notes = T.notes('Data:Laboratory Notes')
    local rows = {}
    for _, one in ipairs(data.nodes) do
        -- A note's `after` is a line under the game's text.
        local after = (notes.get('nodes', one.name) or {}).after
        rows[#rows + 1] = {
            key = one.name,
            -- Other pages link to a node by this anchor (Laboratory#Animal_Farm).
            attrs = { image = 'id="' .. mw.uri.anchorEncode(one.name) .. '"' },
            cells = {
                image = '[[File:' .. one.name .. ' Lab Bonus.png|link=]]',
                name = '<b>' .. one.name .. '</b>',
                effect = T.text(T.withoutTotals(one.text)) .. ((after and after ~= '') and ('<br>' .. after) or ''),
            },
        }
    end
    return T.draw(frame, { name = 'nodes', notes = notes, class = 'wikitable mw-collapsible',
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
    return T.amount(one.itemAmount) .. 'x {{ItemDisplay|' .. one.item .. '}}' ..
        '<br>' .. T.amount(one.mealAmount) .. 'x ' .. meal(one.meal) ..
        '<br>' .. T.amount(one.spiceAmount) .. 'x ' .. spice(one.spice, one.spiceTerritory)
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

-- A jewel a Tesseract upgrade unlocks is not sold at the Jewel Spinner: its cost
-- cell names the upgrade, and it has no date in the rotation.
local function rows(list, picture, effect)
    local out = {}
    for _, one in ipairs(list) do
        local unlocked = one.unlockedBy
        out[#out + 1] = { key = one.name, attrs = { picture = 'id="' .. one.name .. '"' }, cells = {
            picture = '{{Icons|' .. picture .. one.name .. '}}',
            name = '<b>' .. one.name .. '</b>',
            effect = effect(one),
            cost = unlocked and ('Unlocked by the [[Arcane Cultist#The Tesseract|Tesseract]] upgrade ' .. unlocked) or cost(one.cost),
            next = unlocked and '&mdash;' or ('{{#invoke:Lab Rotation|when|' .. one.name .. '}}'),
        } }
    end
    return out
end

function p.jewels(frame)
    return T.draw(frame, { name = 'jewels', notes = T.notes('Data:Laboratory Notes'), class = 'wikitable mw-collapsible',
        caption = 'Jewel Table',
        rows = rows(data.jewels, 'Console Jewel ', function(one) return both(one.text, one.value, one.withNode) end),
        columns = { { id = 'picture', head = 'Image', role = 'image' }, { id = 'name', head = "style='width: 20%;' |Name" },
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
        columns = { { id = 'picture', head = 'Image', role = 'image' }, { id = 'name', head = "style='width: 17%;' | Name" },
            { id = 'effect', head = 'Effect' }, { id = 'cost', head = "style='width: 23%;' |Repository Cost" },
            { id = 'next', head = 'Next Available' } } })
end

-- A ring centred on (x, y): `range` is its radius.
local function ring(root, x, y, range, border, title)
    root:tag('div')
        :attr('title', title)
        :css({ position = 'absolute', left = (x - range) .. 'px', top = (y - range) .. 'px',
               width = (2 * range) .. 'px', height = (2 * range) .. 'px', ['box-sizing'] = 'border-box',
               border = border, ['border-radius'] = '50%', ['z-index'] = 1 })
end

-- One node or jewel: its picture centred on (x, y), named on hover, linking to its row.
local function icon(root, one, half)
    root:tag('div')
        :css({ position = 'absolute', left = (one.x - half) .. 'px', top = (one.y - half) .. 'px',
               ['line-height'] = '0', ['z-index'] = 2 })
        :wikitext('[[File:' .. one.file .. '|link=Laboratory#' .. one.name .. '|' .. one.name .. ']]')
end

function p.board(frame)
    local board = data.board
    local root = mw.html.create('div')
        :css({ position = 'relative', width = board.width .. 'px', height = board.height .. 'px',
               ['max-width'] = 'none' })
    root:tag('span')
        :css({ position = 'absolute', left = '0px', top = '0px', ['z-index'] = 0 })
        :wikitext('[[File:' .. board.background .. '|' .. board.width .. 'x' .. board.height .. 'px|link=]]')
    root:tag('div')
        :attr('title', 'Prism')
        :css({ position = 'absolute', left = board.prism.x .. 'px', top = board.prism.y .. 'px',
               ['line-height'] = '0', ['z-index'] = 2 })
        :wikitext('[[File:' .. board.prism.file .. '|link=|Prism]]')
    for _, list in ipairs({ { data.board.nodes, board.nodeHalf }, { data.board.jewels, board.jewelHalf } }) do
        for _, one in ipairs(list[1]) do
            -- A fixed connection range, the same whatever bonuses connect further.
            if one.fixed then
                ring(root, one.x, one.y, one.range, '2px dashed rgba(255, 255, 255, 0.85)',
                    one.name .. ': connection range ' .. one.range .. ' px, fixed')
            end
            if one.name == board.ring.jewel then
                ring(root, one.x, one.y, board.ring.radius, board.ring.width .. 'px solid ' .. board.ring.colour,
                    one.name .. ': ' .. board.ring.radius .. ' px')
            end
            icon(root, one, list[2])
        end
    end
    return '<div style="overflow-x:auto; max-width:100%;">' .. tostring(root) .. '</div>'
end

return p
