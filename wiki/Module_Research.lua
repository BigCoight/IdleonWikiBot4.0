-- Draws Research's observations, Posty Notes and shapes from the data
-- IdleonWikiBot publishes.
--
-- The data lives at Module:Research/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Research Notes (see Template:TableNote).
--
-- p.observations  every observation: name, Research level, roll, hint, place found
-- p.postyNotes    every Posty Note: picture, text, level unlocked
-- p.shapes        every shape: picture, name, effect

local data = mw.loadJsonData('Module:Research/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Research Notes')
    return notes
end

function p.observations(frame)
    local rows = {}
    for at, one in ipairs(data.observations) do
        rows[#rows + 1] = { key = one.name, cells = {
            name = '[[File:Research Observation ' .. at .. '.png|40px|link=]] ' .. one.name,
            level = T.amount(one.level), roll = T.amount(one.roll), hint = T.text(one.hint), found = T.area(one.found),
        } }
    end
    return T.draw(frame, { name = 'observations', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = ' Observation ' }, { id = 'level', head = ' Research level required ' },
            { id = 'roll', head = ' Roll required ' }, { id = 'hint', head = ' Location Hint ' },
            { id = 'found', head = ' Location Found' } }, rows = rows })
end

function p.postyNotes(frame)
    local rows = {}
    for _, one in ipairs(data.postyNotes) do
        rows[#rows + 1] = { key = tostring(one.index + 1), cells = {
            image = '[[File:Research Posty Note ' .. (one.index + 1) .. '.png|80px|link=]]',
            description = T.text(one.text), level = one.level and T.amount(one.level) or '',
        } }
    end
    return T.draw(frame, { name = 'postyNotes', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Posty Note ' }, { id = 'description', head = ' Description ' },
            { id = 'level', head = ' Level unlocked' } }, rows = rows })
end

function p.shapes(frame)
    local rows = {}
    for _, one in ipairs(data.shapes) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Research Shape ' .. one.name .. '.png|40px|link=]]',
            name = one.name,
            effect = T.text(one.text, { ['{'] = string.format('%.10g', one.bonus),
                ['}'] = string.format('%.10g', 1 + one.bonus / 100) }),
        } }
    end
    return T.draw(frame, { name = 'shapes', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Image ' }, { id = 'name', head = ' Shape ' },
            { id = 'effect', head = ' Effect' } }, rows = rows })
end

return p
