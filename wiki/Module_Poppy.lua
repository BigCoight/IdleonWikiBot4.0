-- Draws Poppy's fish pond tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Poppy/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Poppy Notes (see Template:TableNote).
--
-- p.upgrades     the pond's upgrades: picture, name, effect
-- p.tarUpgrades  the Tar Pit's upgrades: picture, name, effect

local data = mw.loadJsonData('Module:Poppy/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function draw(frame, list, name, picture)
    notes = notes or T.notes('Data:Poppy Notes')
    local rows = {}
    for at, one in ipairs(list) do
        local fill = {}
        if one.perLevel and one.perLevel ~= 0 then fill['{'] = T.perLevel(one.perLevel) end
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:' .. picture .. at .. '.png]]',
            name = one.name,
            effect = T.text(one.text, fill),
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

return p
