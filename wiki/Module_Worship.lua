-- Draws Worship's prayers from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Worship/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Worship Notes (see Template:TableNote).
--
-- p.prayers   every prayer: soul and unlocking wave, prayer, bonus and its range,
--             curse and its range

local data = mw.loadJsonData('Module:Worship/data.json')
local T = require('Module:GameTable')

local p = {}

-- A prayer's value at level L is its level-1 value times max(1, 1 + (L - 1) / 10)
-- (the game's rule). The range runs from level 1 to the prayer's highest level.
local function range(value, maxLevel)
    local top = value * math.max(1, 1 + (maxLevel - 1) / 10)
    return string.format('%.10g', value) .. ' - ' .. string.format('%.10g', top)
end

function p.prayers(frame)
    local rows = {}
    for _, one in ipairs(data.prayers) do
        local anchor = 'Prayers#' .. one.name
        rows[#rows + 1] = { key = one.name, cells = {
            wave = '{{Icons|' .. one.soul .. '}} ' .. string.format('%.0f', one.wave),
            prayer = '[[File:' .. one.name .. '.png|30px|link=' .. anchor .. ']] [[' .. anchor .. '|' .. one.name .. ']]',
            bonus = T.text(one.bonus),
            bonusRange = one.bonus:find('{', 1, true) and range(one.bonusValue, one.maxLevel) or '&mdash;',
            curse = T.text(one.curse),
            -- A bonus or curse with no value to fill has no range.
            curseRange = one.curse:find('{', 1, true) and range(one.curseValue, one.maxLevel) or '&mdash;',
        } }
    end
    return T.draw(frame, { name = 'prayers', notes = T.notes('Data:Worship Notes'), caption = 'Prayers',
        columns = { { id = 'wave', head = 'Wave Unlocked' }, { id = 'prayer', head = 'Prayer' },
            { id = 'bonus', head = 'Bonus' }, { id = 'bonusRange', head = 'Range' },
            { id = 'curse', head = 'Curse' }, { id = 'curseRange', head = 'Range' } }, rows = rows })
end

return p
