-- Draws Summoning's tables from the data IdleonWikiBot publishes.
--
-- The data lives in the tables of Module:Summoning/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
-- The wiki's own facts live on Data:Summoning Notes (see Template:TableNote).
--
-- p.upgrades   one essence colour's upgrades (colour=White ... Teal): picture,
--              name, bonus, cost, highest level
-- p.battles    one stone's battles (colour=White ... Teal), each a
--              {{SummoningBattle/Row}}, which draws the opponent's attack, HP and
--              speed; raw=1 returns the calls unexpanded

local T = require('Module:GameTable')

local p = T.subject('Summoning', {})
local notes

local function reader()
    notes = notes or T.notes('Data:Summoning Notes')
    return notes
end

-- The essence colours in the game's order (the upgrade's colour, from 0), with
-- the letter the wiki's upgrade pictures use.
local COLOURS = {
    { name = 'White', letter = 'W' }, { name = 'Green', letter = 'G' }, { name = 'Yellow', letter = 'Y' },
    { name = 'Blue', letter = 'B' }, { name = 'Purple', letter = 'P' }, { name = 'Red', letter = 'R' },
    { name = 'Cyan', letter = 'C' }, { name = 'Teal', letter = 'T' },
}

-- The colour a call names, from 0, or nil.
local function colourOf(frame)
    for at, one in ipairs(COLOURS) do
        if one.name == frame.args.colour then return at - 1 end
    end
end

-- A call this module cannot answer, said where the call stands.
local function wrong(text)
    return '<span class="error">Module:Summoning: ' .. text .. '</span>'
end

local function notColour(frame)
    return wrong('colour=' .. mw.text.nowiki(tostring(frame.args.colour)) .. ' is not an essence colour')
end

-- A battle row's template parameters, in the order the call writes them. A
-- TableNote argument named after one replaces it.
local BATTLE = { 'Name', 'Enemy', 'BonusID', 'BonusQty', 'Essence', 'Difficulty' }

-- Each battle by its position in the game's lists.
local battleAt
local function battle(at)
    if not battleAt then
        battleAt = {}
        for _, one in ipairs(T.rows('Summoning', 'battles')) do battleAt[one.at] = one end
    end
    return battleAt[at]
end

function p.battles(frame)
    local colour = colourOf(frame)
    if colour == nil then return notColour(frame) end
    local stone
    for _, one in ipairs(T.rows('Summoning', 'stones')) do
        if one.stone == colour then stone = one end
    end
    local shown = COLOURS[colour + 1]
    local reads = reader()
    local name = mw.ustring.lower(shown.name) .. 'Battles'
    local raw, rows = { "{|class='wikitable'", '!Name!!Enemy!!Bonus!!Attack!!HP!!Speed' }, {}
    local ids = { 'name', 'enemy', 'bonus', 'attack', 'hp', 'speed' }
    for _, at in ipairs(stone and stone.opponents or {}) do
        local one = battle(at)
        local values = {
            Name = one.name, Enemy = one.enemy, BonusID = string.format('%.0f', one.bonus),
            BonusQty = T.figure(one.bonusQty), Essence = shown.name,
            Difficulty = one.difficulty and T.figure(one.difficulty) or '',
        }
        local note = reads.get(name, one.name) or {}
        local args, call = {}, { '{{SummoningBattle/Row' }
        for _, param in ipairs(BATTLE) do
            local value = (note[param] and note[param] ~= '') and note[param] or values[param]
            args[param] = value
            call[#call + 1] = param .. '=' .. value
        end
        raw[#raw + 1] = table.concat(call, '|') .. '}}'
        -- The row template computes a battle's attack, health and speed; its
        -- cells go to Module:GameTable as they are.
        local cells, drawn = T.templateCells(frame, 'SummoningBattle/Row', args), {}
        for i, id in ipairs(ids) do drawn[id] = cells[i] or '' end
        rows[#rows + 1] = { key = one.name, cells = drawn }
    end
    -- raw=1 shows the template calls, for checking a note.
    if frame.args.raw == '1' then
        raw[#raw + 1] = '|}'
        return table.concat(raw, '\n')
    end
    -- One form for every colour: a picture, a name (the opponent's, which runs
    -- long enough to read as text), the bonus, and the battle's numbers as chips.
    local out = T.draw(frame, { name = name, form = 'upgrade', title = 'name', rows = rows, columns = {
        { id = 'name', head = 'Name' }, { id = 'enemy', head = 'Enemy' }, { id = 'bonus', head = 'Bonus', role = 'long' },
        { id = 'attack', head = 'Attack' }, { id = 'hp', head = 'HP' }, { id = 'speed', head = 'Speed' } } })
    local problems = reads.problems(name)
    if #problems > 0 then out = out .. '\n' .. table.concat(problems, '\n') end
    return out
end

-- Typed a level, the essence it costs: the bot's formula, before discounts.
local function costs(one, today)
    if not one.costFormula then return today end
    return T.costs({ formula = one.costFormula, max = one.maxLevel, today = today, note = 'Before discounts.' })
end

function p.upgrades(frame)
    local colour = colourOf(frame)
    if colour == nil then return notColour(frame) end
    local shown = COLOURS[colour + 1]
    local essence = '[[File:Summoning_Essence_' .. shown.name .. '.png|link=]]'
    local rows, count = {}, 0
    for _, one in ipairs(T.rows('Summoning', 'upgrades')) do
        if one.colour == colour then
            count = count + 1
            rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
                image = '[[File:Summoning_Upgrade_' .. shown.letter .. ' ' .. count .. '.png|link=]]',
                name = one.name,
                -- } is the bonus as a discount where the board draws it as one.
                description = T.text(T.withoutTotals(one.text), { ['{'] = T.perLevel(one.perLevel),
                    ['}'] = one.discount and ('100 × (1 − 1 ÷ (1 + ' .. T.perLevel(one.perLevel) .. ' ÷ 100))') or nil }) .. (one.capNote and ('<br>' .. one.capNote) or ''),
                -- An upgrade with one level is bought once: its increment is never used.
                cost = costs(one, "'''Base Cost:''' " .. T.amount(one.cost) .. (one.maxLevel == 1 and '' or
                    ("<br>'''Increment:''' " .. T.amount(one.costExponent) .. 'x'))),
                max = one.maxLevel and T.amount(one.maxLevel) or '&mdash;',
            } }
        end
    end
    return T.draw(frame, { name = mw.ustring.lower(shown.name), notes = reader(),
        class = 'wikitable mw-collapsible mw-collapsed', caption = essence .. ' ' .. shown.name .. ' Essence Upgrades',
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description' }, { id = 'cost', head = essence .. ' Cost' },
            { id = 'max', head = 'Max Lvl' } }, rows = rows })
end

-- {{#invoke:Summoning|essence|2}}: an essence by the game's number (from 0), as
-- its icon and name; the changelog draws a `Summon 2` cost with it. The icon is
-- the one the game draws beside the essence's count (the stone's `essenceIcon`);
-- the stone pictures stay on the upgrade tables' headings.
function p.essence(frame)
    local number = tonumber(frame.args[1]) or -1
    local one = COLOURS[number + 1]
    local icon
    for _, stone in ipairs(T.rows('Summoning', 'stones')) do
        if stone.stone == number then icon = stone.essenceIcon end
    end
    if not one or not icon then
        return wrong(mw.text.nowiki(tostring(frame.args[1])) .. ' is not an essence number')
    end
    return '[[File:' .. icon .. '|middle|link=Summoning|alt=' .. one.name .. ' Essence]] ' .. one.name .. ' Essence'
end

return p