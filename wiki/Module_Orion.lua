-- Draws Orion's feather upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Orion/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Orion Notes (see Template:TableNote).
--
-- p.upgrades  every upgrade: picture, name, feathers to unlock, effect
-- p.bonuses   the bonuses Bonuses of Orion grants in turn: picture, bonus per turn
-- p.megas     the Megafeathers The Great Mega Reset gives: picture, name, effect

local data = mw.loadJsonData('Module:Orion/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

function p.upgrades(frame)
    notes = notes or T.notes('Data:Orion Notes')
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        -- The screen's own fills: } per level, @ a discount per level, { the
        -- restart multiplier (restartBase to the resets made plus one).
        local fill = {}
        if one.fillPerLevel then fill['}'] = T.perLevel(one.fillPerLevel) end
        if data.discountPerLevel then
            fill['@'] = '100 × (1 − 1 ÷ (1 + ' .. T.perLevel(data.discountPerLevel) .. ' ÷ 100))'
        end
        if data.restartBase then
            fill['{'] = '{' .. string.format('%.10g', data.restartBase) .. '^(resets + 1)}'
        end
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Orion Upgrade ' .. at .. '.png|link=]]',
            name = one.name,
            unlock = T.amount(one.unlock),
            -- Typed a level, its cost follows: the bot's formula, before discounts.
            effect = T.text(one.text, fill) .. (one.costFormula and
                T.costs({ formula = one.costFormula, note = 'Before discounts.' }) or ''),
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'unlock', head = 'Feathers to Unlock' }, { id = 'effect', head = 'Bonus Per Level' } },
        rows = rows })
end

function p.bonuses(frame)
    notes = notes or T.notes('Data:Orion Notes')
    local rows = {}
    for at, one in ipairs(data.bonuses) do
        rows[#rows + 1] = { key = tostring(at), cells = {
            image = '[[File:Orion_Bonus_' .. at .. '.png|link=]]',
            bonus = T.text(one.text, { ['{'] = T.amount(one.amount) }),
        } }
    end
    return T.draw(frame, { name = 'bonuses', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'bonus', head = 'Stat Bonus per Upgrade' } },
        rows = rows })
end

-- The last Megafeather repeats: its { is what it gives when first given.
function p.megas(frame)
    notes = notes or T.notes('Data:Orion Notes')
    local rows = {}
    for at, one in ipairs(data.megas) do
        local fill = {}
        if one.repeatFirst then fill['{'] = T.amount(one.repeatFirst) end
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Orion Megafeather ' .. at .. '.png|link=]]',
            name = one.name,
            effect = T.text(one.text, fill),
        } }
    end
    return T.draw(frame, { name = 'megas', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'effect', head = 'Description' } }, rows = rows })
end

return p
