-- Draws the Laboratory's mainframe nodes from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Laboratory/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Laboratory Notes (see Template:TableNote).
--
-- p.nodes   every node on the mainframe from the start: picture, name, effect

local data = mw.loadJsonData('Module:Laboratory/data.json')
local T = require('Module:GameTable')

local p = {}

function p.nodes(frame)
    local rows = {}
    for _, one in ipairs(data.nodes) do
        rows[#rows + 1] = {
            key = one.name,
            -- Other pages link to a node by this anchor (Laboratory#Animal_Farm).
            attrs = { image = 'id="' .. mw.uri.anchorEncode(one.name) .. '"' },
            cells = {
                image = '[[File:' .. one.name .. ' Lab Bonus.png|link=]]',
                name = '<b>' .. one.name .. '</b>',
                effect = T.text(T.withoutTotals(one.text)),
            },
        }
    end
    return T.draw(frame, { name = 'nodes', notes = T.notes('Data:Laboratory Notes'), class = 'wikitable mw-collapsible',
        columns = { { id = 'image', head = 'Image ' }, { id = 'name', head = 'Name' }, { id = 'effect', head = ' Effect' } },
        rows = rows })
end

return p
