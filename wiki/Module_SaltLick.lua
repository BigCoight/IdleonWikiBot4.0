-- Draws the Salt Lick's upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:SaltLick/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Salt Lick Notes (see Template:TableNote).
--
-- p.upgrades  every upgrade: its text, material, the cost of every level,
--             its bonus a level and at the most, and its most levels

local data = mw.loadJsonData('Module:SaltLick/data.json')
local T = require('Module:GameTable')

local p = {}

local function figure(value)
    return string.format('%.10g', value)
end

function p.upgrades(frame)
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        -- The bonus's unit is the game's text's: "+{%" is a percentage.
        local unit = one.text:find('{%', 1, true) and '%' or ''
        rows[#rows + 1] = { key = at, maxLevel = one.maxLevel, cells = {
            text = T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }),
            material = '{{ItemDisplay|' .. one.material .. '}}',
            -- Typed a level, the salt it costs: the bot's formula.
            cost = one.costFormula and T.costs({ formula = one.costFormula, max = one.maxLevel,
                unit = 'x ' .. one.material, today = T.amount(one.totalCost) }) or T.amount(one.totalCost),
            bonus = '+' .. T.perLevel(one.perLevel) .. unit .. '<br />+' .. figure(one.perLevel * one.maxLevel) .. unit .. ' Max',
            max = T.amount(one.maxLevel),
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = T.notes('Data:Salt Lick Notes'), class = 'wikitable Building',
        caption = frame.args.caption, rows = rows, columns = {
            { id = 'text', head = 'Description' }, { id = 'material', head = 'Material' },
            { id = 'cost', head = 'Total Cost' }, { id = 'bonus', head = 'Bonus' }, { id = 'max', head = 'Max Level' } } })
end

return p
