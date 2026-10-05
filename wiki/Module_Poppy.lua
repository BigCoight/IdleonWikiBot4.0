-- Draws Poppy's fish pond tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Poppy/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Poppy Notes (see Template:TableNote).
--
-- p.upgrades     the pond's upgrades: picture, name, effect
-- p.tarUpgrades  the Tar Pit's upgrades: picture, name, effect
-- p.bonuses      the bonuses Bonuses from Poppy grants in turn: picture, bonus per turn
-- p.megas        the Megafish Greatest Catch gives: picture, name, effect

local data = mw.loadJsonData('Module:Poppy/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function draw(frame, list, name, picture)
    notes = notes or T.notes('Data:Poppy Notes')
    local rows = {}
    for at, one in ipairs(list) do
        -- { is the bonus, ] 1 plus it in hundredths, ~ it as a discount.
        local fill = {}
        if one.perLevel and one.perLevel ~= 0 then
            fill['{'] = T.perLevel(one.perLevel)
            fill[']'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')'
            fill['~'] = '100 × (1 − 1 ÷ (1 + ' .. T.perLevel(one.perLevel) .. ' ÷ 100))'
        end
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:' .. picture .. at .. '.png|link=]]',
            name = one.name,
            -- Typed a level, its cost follows: the bot's formula, before discounts.
            effect = T.text(one.text, fill) .. (one.costFormula and
                T.costs({ formula = one.costFormula, note = 'Before discounts.' }) or ''),
        } }
    end
    return T.draw(frame, { name = name, notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Upgrade' }, { id = 'name' },
            { id = 'effect', head = 'Effect' } }, rows = rows })
end

function p.upgrades(frame)
    return draw(frame, data.upgrades, 'upgrades', 'Poppy_Upgrade_')
end

function p.tarUpgrades(frame)
    return draw(frame, data.tarUpgrades, 'tarUpgrades', 'Poppy_Tar Upgrade_')
end

function p.bonuses(frame)
    notes = notes or T.notes('Data:Poppy Notes')
    local rows = {}
    for at, one in ipairs(data.bonuses) do
        rows[#rows + 1] = { key = tostring(at), cells = {
            image = '[[File:Poppy_Bonus_' .. at .. '.png|link=]]',
            bonus = T.text(one.text, { ['{'] = T.amount(one.amount) }),
        } }
    end
    return T.draw(frame, { name = 'bonuses', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'bonus', head = 'Bonus per Level' } },
        rows = rows })
end

-- The last Megafish repeats: its { is what it gives when first given.
function p.megas(frame)
    notes = notes or T.notes('Data:Poppy Notes')
    local rows = {}
    for at, one in ipairs(data.megas) do
        local fill = {}
        if one.repeatFirst then fill['{'] = T.amount(one.repeatFirst) end
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Poppy Megafish ' .. at .. '.png|link=]]',
            name = one.name,
            effect = T.text(one.text, fill),
        } }
    end
    return T.draw(frame, { name = 'megas', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Megafish' }, { id = 'name' },
            { id = 'effect', head = 'Description' } }, rows = rows })
end

return p
