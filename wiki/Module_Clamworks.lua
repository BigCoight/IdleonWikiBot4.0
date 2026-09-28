-- Draws the Clamworks' promotions from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Clamworks/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Clamworks Notes (see Template:TableNote).
--
-- p.promotions  every promotion level and the bonus it gives

local data = mw.loadJsonData('Module:Clamworks/data.json')
local T = require('Module:GameTable')

local p = {}

function p.promotions(frame)
    local notes = T.notes('Data:Clamworks Notes')
    local rows = {}
    for _, one in ipairs(data.promotions) do
        rows[#rows + 1] = { key = tostring(one.level), cells = {
            level = tostring(one.level), effect = T.text(one.text),
        } }
    end
    return T.draw(frame, { name = 'promotions', notes = notes, caption = frame.args.caption,
        columns = { { id = 'level', head = 'Level' }, { id = 'effect', head = 'Effect' } }, rows = rows })
end

return p
