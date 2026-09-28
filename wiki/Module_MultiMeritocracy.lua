-- Draws Multi Meritocracy's bonuses from the data IdleonWikiBot publishes.
--
-- The data lives at Module:MultiMeritocracy/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:Multi Meritocracy Notes (see Template:TableNote).
--
-- p.bonuses   every bonus: picture, bonus at its base value

local data = mw.loadJsonData('Module:MultiMeritocracy/data.json')
local T = require('Module:GameTable')

local p = {}

function p.bonuses(frame)
    local rows = {}
    for _, one in ipairs(data.bonuses) do
        local number = string.format('%.0f', one.index)
        rows[#rows + 1] = { key = number, cells = {
            image = '[[File:Meritocracy Bonus ' .. number .. '.png|link=]]', buff = T.text(one.text, T.base(one.value)),
        } }
    end
    return T.draw(frame, { name = 'bonuses', notes = T.notes('Data:Multi Meritocracy Notes'),
        columns = { { id = 'image', head = 'Image' }, { id = 'buff', head = 'Buff' } }, rows = rows })
end

return p
