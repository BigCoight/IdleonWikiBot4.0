-- Draws Bubba's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Bubba/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Bubba Notes (see Template:TableNote).
--
-- p.upgrades  every upgrade: picture, name, effect
-- p.gifts     every gift: picture, name, description
-- p.bonuses   every bonus Bubba gives the rest of the game, per level

local data = mw.loadJsonData('Module:Bubba/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Bubba Notes')
    return notes
end

function p.upgrades(frame)
    local rows = {}
    for _, one in ipairs(data.upgrades) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:BubbaUpgrade' .. (one.index + 1) .. '.png]]',
            name = one.name,
            effect = T.text(one.text, { ['{'] = T.perLevel(one.bonus) }),
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Upgrade' }, { id = 'name' },
            { id = 'effect', head = 'Effect' } }, rows = rows })
end

function p.gifts(frame)
    local rows = {}
    for _, one in ipairs(data.gifts) do
        local amount = string.format('%.10g', one.bonus)
        local multi = string.format('%.10g', 1 + one.bonus / 100)
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Bubba Gift ' .. (one.index + 1) .. '.png]]',
            name = one.name,
            description = T.text(one.text, { ['{'] = amount, ['}'] = multi }),
        } }
    end
    return T.draw(frame, { name = 'gifts', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Gift' }, { id = 'name' },
            { id = 'description', head = 'Description' } }, rows = rows })
end

-- The column says "per level", so the amount is written plainly in the text.
function p.bonuses(frame)
    local rows = {}
    for _, one in ipairs(data.bonuses) do
        rows[#rows + 1] = { key = tostring(one.index), cells = {
            image = '[[File:Bubba Bonus ' .. one.index .. '.png|link=]]',
            bonus = T.text(one.text, { ['{'] = string.format('%.10g', one.perLevel) }),
        } }
    end
    return T.draw(frame, { name = 'bonuses', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = 'Image' }, { id = 'bonus', head = 'Bonus per Level' } }, rows = rows })
end

return p
