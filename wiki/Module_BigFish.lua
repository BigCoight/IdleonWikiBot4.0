-- Draws the Big Fish's shop from the data IdleonWikiBot publishes.
--
-- The data lives at Module:BigFish/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This module
-- is safe to edit -- it is presentation.
--
-- p.advice  every piece of advice the Big Fish sells: its name and the game's
--           text, its bonus written X as the game's screen fills it from a save

local data = mw.loadJsonData('Module:BigFish/data.json')
local T = require('Module:GameTable')

local p = {}

function p.advice(frame)
    local rows = {}
    for _, one in ipairs(data.advice) do
        rows[#rows + 1] = { key = one.name, cells = { name = one.name, info = T.text(one.text) } }
    end
    return T.draw(frame, { caption = frame.args.caption or 'Advice 4 $', rows = rows,
        columns = { { id = 'name', head = 'Name' }, { id = 'info', head = 'Info' } } })
end

return p
