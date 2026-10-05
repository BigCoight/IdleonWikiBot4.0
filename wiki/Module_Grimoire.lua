-- Draws the Death Bringer's Grimoire upgrades from the data IdleonWikiBot
-- publishes.
--
-- The data lives at Module:Grimoire/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Grimoire Notes (see Template:TableNote).
--
-- p.upgrades   every upgrade: picture, name, bonus, bone, upgrades needed first,
--              highest level, notes

local data = mw.loadJsonData('Module:Grimoire/data.json')
local T = require('Module:GameTable')

local p = {}

function p.upgrades(frame)
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {
            -- The game marks a name with (#) where its screen shows a count.
            image = '[[File:GrimoireUpg' .. (at - 1) .. '.png|link=]]', name = (one.name:gsub('%s*%(#%)', '')),
            -- } is the bonus as a multiplier; "Target: $" names the player's current target.
            bonus = T.text(T.withoutTotals(one.text:gsub('%s*Target:%s*%$', '')), {
                ['{'] = T.perLevel(one.perLevel),
                ['}'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')',
            }),
            -- Typed a level, the bones it costs: the bot's formula, before discounts.
            bone = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                unit = 'x ' .. one.cost.name, note = 'Before discounts.',
                today = '{{Icons|' .. one.cost.id:lower() .. '|text=' .. one.cost.name .. '}}' })
                or '{{Icons|' .. one.cost.id:lower() .. '|text=' .. one.cost.name .. '}}',
            requires = T.amount(one.requires),
            max = one.maxLevel and T.amount(one.maxLevel) or '', note = '',
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Grimoire Notes'), caption = 'All Grimoire upgrades',
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' }, { id = 'bonus', head = 'Bonus' },
            { id = 'bone', head = 'Bone Type' }, { id = 'requires', head = 'Upg To Unlock' },
            { id = 'max', head = 'Max level' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

return p
