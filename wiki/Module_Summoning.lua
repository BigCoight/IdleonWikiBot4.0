-- Draws Summoning's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Summoning/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Summoning Notes (see Template:TableNote).
--
-- p.upgrades   one essence colour's upgrades (colour=White ... Teal): picture,
--              name, bonus, cost, highest level
-- p.battles    one stone's battles (colour=White ... Teal), each a
--              {{SummoningBattle/Row}}, which draws the opponent's attack, HP and
--              speed; raw=1 returns the calls unexpanded

local data = mw.loadJsonData('Module:Summoning/data.json')
local T = require('Module:GameTable')

local p = {}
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

-- The game's text without the lines that report the player's running total
-- ("Total bonus: +}%", "Cost resets in"): the wiki has no save to fill them from.
local function unsaved(text)
    local kept = {}
    for line in mw.text.gsplit(text, '@', true) do
        local trimmed = mw.text.trim(line)
        if not (trimmed:find('^Total [Bb]onus') or trimmed:find('^Cost resets in')) then
            kept[#kept + 1] = line
        end
    end
    return table.concat(kept, '@')
end

-- The colour a call names, from 0, or nil.
local function colourOf(frame)
    for at, one in ipairs(COLOURS) do
        if one.name == frame.args.colour then return at - 1 end
    end
end

local function notColour(frame)
    return '<span class="error">Module:Summoning: colour=' .. mw.text.nowiki(tostring(frame.args.colour)) ..
        ' is not an essence colour</span>'
end

-- A battle row's template parameters, in the order the call writes them. A
-- TableNote argument named after one replaces it.
local BATTLE = { 'Name', 'Enemy', 'BonusID', 'BonusQty', 'Essence', 'Difficulty' }

-- Each battle by its position in the game's lists.
local battleAt
local function battle(at)
    if not battleAt then
        battleAt = {}
        for _, one in ipairs(data.battles) do battleAt[one.at] = one end
    end
    return battleAt[at]
end

function p.battles(frame)
    local colour = colourOf(frame)
    if colour == nil then return notColour(frame) end
    local stone
    for _, one in ipairs(data.stones) do
        if one.stone == colour then stone = one end
    end
    local shown = COLOURS[colour + 1]
    local reads = reader()
    local name = mw.ustring.lower(shown.name) .. 'Battles'
    local out = { "{|class='wikitable'", '!Name!!Enemy!!Bonus!!Attack!!HP!!Speed' }
    for _, at in ipairs(stone and stone.opponents or {}) do
        local one = battle(at)
        local values = {
            Name = one.name, Enemy = one.enemy, BonusID = string.format('%.0f', one.bonus),
            BonusQty = string.format('%.10g', one.bonusQty), Essence = shown.name,
            Difficulty = one.difficulty and string.format('%.10g', one.difficulty) or '',
        }
        local note = reads.get(name, one.name) or {}
        local call = { '{{SummoningBattle/Row' }
        for _, param in ipairs(BATTLE) do
            local value = (note[param] and note[param] ~= '') and note[param] or values[param]
            call[#call + 1] = param .. '=' .. value
        end
        out[#out + 1] = table.concat(call, '|') .. '}}'
    end
    out[#out + 1] = '|}'
    for _, line in ipairs(reads.problems(name)) do out[#out + 1] = line end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

function p.upgrades(frame)
    local colour = colourOf(frame)
    if colour == nil then return notColour(frame) end
    local shown = COLOURS[colour + 1]
    local essence = '[[File:Summoning_Essence_' .. shown.name .. '.png|link=]]'
    local rows, count = {}, 0
    for _, one in ipairs(data.upgrades) do
        if one.colour == colour then
            count = count + 1
            rows[#rows + 1] = { key = one.name, cells = {
                image = '[[File:Summoning_Upgrade_' .. shown.letter .. ' ' .. count .. '.png|link=]]',
                name = one.name,
                description = T.text(unsaved(one.text), { ['{'] = T.perLevel(one.perLevel) }),
                -- An upgrade with one level is bought once: its increment is never used.
                cost = "'''Base Cost:''' " .. T.amount(one.cost) .. (one.maxLevel == 1 and '' or
                    ("<br>'''Increment:''' " .. string.format('%.10g', one.costExponent) .. 'x')),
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

return p
