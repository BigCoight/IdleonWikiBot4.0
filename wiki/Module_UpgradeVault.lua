-- Draws the Upgrade Vault's upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:UpgradeVault/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Upgrade Vault Notes (see Template:TableNote), the rows' highlights and
-- the cost cells among them.
--
-- p.upgrades   every upgrade: picture and name, bonus and highest level, cost,
--              upgrades needed first, notes

local data = mw.loadJsonData('Module:UpgradeVault/data.json')
local T = require('Module:GameTable')

local p = {}

function p.upgrades(frame)
    local rows = {}
    for _, one in ipairs(data.upgrades) do
        rows[#rows + 1] = { key = one.name, cells = {
            upgrade = '[[File:Upgrade_Vault_' .. one.name .. '.png|link=]]<br><h6>' .. one.name,
            bonus = T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }) .. "<br>'''Max Level:''' " ..
                T.amount(one.maxLevel),
            cost = '',
            requires = one.requires == 0 and 'Initially' or T.amount(one.requires),
            note = '',
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Upgrade Vault Notes'),
        caption = 'Upgrade Vault Bonuses',
        columns = { { id = 'upgrade', head = 'Upgrade' }, { id = 'bonus', head = 'Bonus' }, { id = 'cost', head = 'Cost' },
            { id = 'requires', head = 'Upgrades Required' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

return p
