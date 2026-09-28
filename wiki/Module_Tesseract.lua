-- Draws the Arcane Cultist's Tesseract upgrades from the data IdleonWikiBot
-- publishes.
--
-- The data lives at Module:Tesseract/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Tesseract Notes (see Template:TableNote); the tachyon each upgrade costs
-- is among them.
--
-- p.upgrades   every upgrade: picture, name, bonus, tachyon, upgrades needed
--              first, highest level

local data = mw.loadJsonData('Module:Tesseract/data.json')
local T = require('Module:GameTable')

local p = {}

function p.upgrades(frame)
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:ArcaneUpg' .. (at - 1) .. '.png|link=]]', name = one.name,
            bonus = T.text(T.withoutTotals(one.text), { ['{'] = T.perLevel(one.perLevel) }),
            tachyon = '', requires = T.amount(one.requires),
            max = one.maxLevel and T.amount(one.maxLevel) or '',
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Tesseract Notes'), caption = 'All Tesseract upgrades',
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' }, { id = 'bonus', head = 'Bonus' },
            { id = 'tachyon', head = 'Tachyon Type' }, { id = 'requires', head = 'Upg To Unlock' },
            { id = 'max', head = 'Max level' } }, rows = rows })
end

return p
