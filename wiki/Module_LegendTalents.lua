-- Draws the Legend Talents from the data IdleonWikiBot publishes.
--
-- The data lives at Module:LegendTalents/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts
-- live on Data:Legend Talents Notes (see Template:TableNote).
--
-- p.talents  every talent: picture, name, description, most levels

local data = mw.loadJsonData('Module:LegendTalents/data.json')
local T = require('Module:GameTable')

local p = {}

function p.talents(frame)
    local notes = T.notes('Data:Legend Talents Notes')
    local rows = {}
    for at, one in ipairs(data.talents) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Legend Talent ' .. at .. '.png]]',
            name = one.name,
            description = T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }),
            max = T.amount(one.maxLevel),
        } }
    end
    return T.draw(frame, { name = 'talents', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description' }, { id = 'max', head = 'MaxLV' } }, rows = rows })
end

return p
