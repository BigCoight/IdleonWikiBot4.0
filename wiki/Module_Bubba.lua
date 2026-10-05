-- Draws Bubba's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Bubba/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Bubba Notes (see Template:TableNote).
--
-- p.upgrades  every upgrade: picture, name, effect
-- p.gifts     every gift: picture, name, description
-- p.bonuses   every bonus Bubba gives the rest of the game, per level
-- p.megaflesh every Megaflesh: picture, name, description

local data = mw.loadJsonData('Module:Bubba/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Bubba Notes')
    return notes
end

-- An upgrade's $: a discount for those the screen draws as one, Happi Boi's
-- pats per hour, or Buyer Grin's Happiness per upgrade (the game's rules).
local function dollar(one, per)
    local f = data.fills
    if not f then return nil end
    for _, at in ipairs(f.discounts) do
        if at == one.index then return '100 × (1 − 1 ÷ (1 + ' .. per .. ' ÷ 100))' end
    end
    if one.index == 1 then
        return '{log₂(level) + min(level, ' .. string.format('%.10g', f.patsCap) .. '), rounded up}'
    elseif one.index == 5 then
        return '{min(1, ' .. per .. ') + ' .. string.format('%.10g', f.happinessMost) .. ' × ' .. per ..
            ' ÷ (' .. string.format('%.10g', f.happinessHalf) .. ' + ' .. per .. ')}'
    end
    return nil
end

-- The text without the lines holding a timer from the player's save (~).
local function withoutTimers(text)
    local kept = {}
    for line in mw.text.gsplit(text, '@', true) do
        if not line:find('~', 1, true) then kept[#kept + 1] = line end
    end
    return table.concat(kept, '@')
end

function p.upgrades(frame)
    local rows = {}
    for _, one in ipairs(data.upgrades) do
        local per = T.perLevel(one.bonus)
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
            image = '[[File:BubbaUpgrade' .. (one.index + 1) .. '.png|link=]]',
            name = one.name,
            -- { is the bonus, } the bonus as a multiplier; typed a level, its cost
            -- follows: the bot's formula, before discounts.
            effect = T.text(withoutTimers(one.text), { ['{'] = per,
                ['}'] = '(1 + ' .. T.perLevel(one.bonus / 100) .. ')', ['$'] = dollar(one, per) }) ..
                (one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                    note = 'Before discounts.' }) or ''),
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Upgrade' }, { id = 'name' },
            { id = 'effect', head = 'Effect' } }, rows = rows })
end

function p.gifts(frame)
    local rows = {}
    for _, one in ipairs(data.gifts) do
        local amount = string.format('%.10g', one.bonus)
        local multi = string.format('%.10g', 1 + one.bonus / 100)
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Bubba Gift ' .. (one.index + 1) .. '.png|link=]]',
            name = one.name,
            description = T.text(one.text, { ['{'] = amount, ['}'] = multi }),
        } }
    end
    return T.draw(frame, { name = 'gifts', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Gift' }, { id = 'name' },
            { id = 'description', head = 'Description' } }, rows = rows })
end

-- The column says "per level", so the amount is written plainly in the text.
function p.bonuses(frame)
    local rows = {}
    for _, one in ipairs(data.bonuses) do
        rows[#rows + 1] = { key = tostring(one.index), cells = {
            image = '[[File:Bubba Bonus ' .. one.index .. '.png|link=]]',
            bonus = T.text(one.text, { ['{'] = string.format('%.10g', one.perLevel) }),
        } }
    end
    return T.draw(frame, { name = 'bonuses', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'bonus', head = 'Bonus per Level' } }, rows = rows })
end

-- The screen's $ for a Megaflesh: CHROMATIC MEAT's is 2 + (Megaflesh owned - 12) / 5,
-- written as its curve; GLAZED HAM's is the player's running total, on a line
-- of its own ("Current Bonus:"), which is left out.
local MEGAFLESH_FILL = { [11] = "'''{2 + 0.2 per Megaflesh owned past 12}'''" }

local function withoutCurrent(text)
    local kept = {}
    for line in mw.text.gsplit(text, '@', true) do
        if not mw.text.trim(line):lower():find('^current bonus') then kept[#kept + 1] = line end
    end
    return table.concat(kept, '@')
end

function p.megaflesh(frame)
    local rows = {}
    for _, one in ipairs(data.megaflesh) do
        local name = T.name(one.name)
        rows[#rows + 1] = { key = name, cells = {
            image = '[[File:Bubba Megaflesh ' .. (one.index + 1) .. '.png]]',
            name = name,
            description = T.text(withoutCurrent(one.text), { ['$'] = MEGAFLESH_FILL[one.index] }),
        } }
    end
    return T.draw(frame, { name = 'megaflesh', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Megaflesh' }, { id = 'name' },
            { id = 'description', head = 'Description' } }, rows = rows })
end

return p
