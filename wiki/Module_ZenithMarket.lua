-- Draws the Zenith Market from the data IdleonWikiBot publishes.
--
-- The data lives at Module:ZenithMarket/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:Zenith Market Notes (see Template:TableNote).
--
-- p.purchases  every purchase: name, bonus per level, most levels, cost to unlock,
--              and every level's cost summed (the game's rule, in the data)

local data = mw.loadJsonData('Module:ZenithMarket/data.json')
local T = require('Module:GameTable')

local p = {}

function p.purchases(frame)
    local notes = T.notes('Data:Zenith Market Notes')
    local rows = {}
    for _, one in ipairs(data.purchases) do
        local multi = string.format('%.10g', 1 + one.perLevel / 100)
        rows[#rows + 1] = { key = T.name(one.name), cells = {
            name = T.name(one.name),
            bonus = T.text(one.text, { ['{'] = string.format('%.10g', one.perLevel), ['}'] = multi }),
            max = T.amount(one.maxLevel),
            cost = T.amount(one.unlockCost),
            total = T.amount(one.costToMax),
        } }
    end
    return T.draw(frame, { name = 'purchases', notes = notes, caption = frame.args.caption,
        columns = { { id = 'name', head = 'Name' }, { id = 'bonus', head = 'Bonus (per level)' },
            { id = 'max', head = 'Max Level' }, { id = 'cost', head = 'Cost to unlock' },
            { id = 'total', head = 'Cost to Max' } }, rows = rows })
end

return p
