-- Draws the Big Fish's shop from the data IdleonWikiBot publishes.
--
-- The data lives at Module:BigFish/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This module
-- is safe to edit -- it is presentation.
--
-- p.advice  every piece of advice the Big Fish sells: its name and the game's
--           text, its bonus filled from its curve, with a level box

local data = mw.loadJsonData('Module:BigFish/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

-- A number as the curve writes it: whole where it is whole.
local function plain(value)
    if value == math.floor(value) then
        return string.format('%d', value)
    end
    return tostring(value)
end

-- The curve in place of the game's marks. A piece of advice gives
-- max × level ÷ (half + level): `{` is that bonus, `}` a multiplier the game
-- applies as 1 + bonus ÷ 100. The data's curve fills them per level; without
-- it, the curve is written out.
local function curve(one)
    if one.curve then
        return { ['{'] = "'''" .. PerLevel.text(one.curve) .. "'''",
            ['}'] = "'''" .. PerLevel.text(one.curve, 'multi') .. "'''" }
    end
    local half = plain(data.half)
    return {
        ['{'] = "'''{" .. plain(one.max) .. ' × level ÷ (' .. half .. " + level)}'''",
        ['}'] = "'''{1 + " .. plain(one.max / 100) .. ' × level ÷ (' .. half .. " + level)}'''",
    }
end

function p.advice(frame)
    local rows = {}
    for _, one in ipairs(data.advice) do
        rows[#rows + 1] = { key = one.name, cells = { name = one.name, info = T.text(one.text, curve(one)) } }
    end
    return T.draw(frame, { caption = frame.args.caption or 'Advice 4 $', rows = rows,
        columns = { { id = 'name', head = 'Name' }, { id = 'info', head = 'Info' } } })
end

return p