-- Draws Orion's feather upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Orion/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Orion Notes (see Template:TableNote).
--
-- p.upgrades  every upgrade: picture, name, feathers to unlock, effect

local data = mw.loadJsonData('Module:Orion/data.json')
local T = require('Module:GameTable')

local p = {}

function p.upgrades(frame)
    local notes = T.notes('Data:Orion Notes')
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        local fill = {}
        if one.perLevel and one.perLevel ~= 0 then fill['{'] = T.perLevel(one.perLevel) end
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Orion Upgrade ' .. at .. '.png|link=]]',
            name = one.name,
            unlock = T.amount(one.unlock),
            effect = T.text(one.text, fill),
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'unlock', head = 'Feathers to Unlock' }, { id = 'effect', head = 'Bonus Per Level' } },
        rows = rows })
end

return p
