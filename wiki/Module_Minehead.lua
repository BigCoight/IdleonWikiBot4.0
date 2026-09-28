-- Draws Mr Minehead's Depth Charge upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Minehead/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts, the
-- Research level each upgrade needs among them, live on Data:Minehead Notes
-- (see Template:TableNote).
--
-- p.upgrades  every upgrade: picture, name, most levels, effect, Research level

local data = mw.loadJsonData('Module:Minehead/data.json')
local T = require('Module:GameTable')

local p = {}

function p.upgrades(frame)
    local notes = T.notes('Data:Minehead Notes')
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Minehead Upgrade ' .. at .. '.png|link=]]',
            name = one.name,
            max = T.amount(one.maxLevel),
            -- { is the bonus, } the bonus as a multiplier.
            effect = T.text(one.text, { ['{'] = T.perLevel(one.perLevel),
                ['}'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')' }),
            research = one.research and T.amount(one.research) or '',
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Name' }, { id = 'name' },
            { id = 'max', head = 'Max Level' }, { id = 'effect', head = 'Description' },
            { id = 'research', head = 'Research Level Required' } }, rows = rows })
end

return p
