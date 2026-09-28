-- Draws Cooking's meals from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Cooking/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Cooking Notes (see Template:TableNote).
--
-- p.meals   every meal: name, bonus per level, flavour text

local data = mw.loadJsonData('Module:Cooking/data.json')
local T = require('Module:GameTable')

local p = {}

function p.meals(frame)
    local rows = {}
    for _, one in ipairs(data.meals) do
        rows[#rows + 1] = { key = one.name, cells = {
            name = '{{Icons|' .. one.name .. '|text=' .. one.name .. '}}',
            effect = T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }),
            flavour = T.text(one.flavour),
        } }
    end
    return T.draw(frame, { name = 'meals', notes = T.notes('Data:Cooking Notes'), class = 'wikitable mw-collapsible',
        columns = { { id = 'name', head = 'Name' }, { id = 'effect', head = 'Effect' },
            { id = 'flavour', head = 'Flavor Text' } }, rows = rows })
end

return p
