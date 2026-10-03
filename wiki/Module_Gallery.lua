-- Draws The Gallery's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Gallery/data.json and is written by the bot from the
-- game's own rules. Do not edit that page: the next run replaces it. This module
-- is safe to edit -- it is presentation. A slot type's name is on
-- Data:Gallery Notes.
--
-- p.grades    each showcase slot grade and the trophy effect it gives
-- p.nametags  the bonus multiplier by nametags deposited

local data = mw.loadJsonData('Module:Gallery/data.json')
local T = require('Module:GameTable')

local p = {}

local notes
local function reader()
    notes = notes or T.notes('Data:Gallery Notes')
    return notes
end

-- A multiplier as a percentage of the trophy's bonus.
local function percent(value)
    return string.format('%g%%', value * 100)
end

function p.grades(frame)
    local rows = {}
    for _, one in ipairs(data.grades) do
        rows[#rows + 1] = { key = one.grade, cells = {
            type = 'n/a', tier = 'Tier ' .. string.format('%d', one.grade), effect = percent(one.multiplier),
        } }
    end
    return T.draw(frame, { name = 'grades', notes = reader(), form = 'table', caption = 'Showcase Slot Tier', rows = rows,
        columns = { { id = 'type', head = 'Slot Type Name' }, { id = 'tier', head = 'Slot Tier' }, { id = 'effect', head = 'Trophy Effect' } } })
end

function p.nametags(frame)
    local rows = {}
    for _, one in ipairs(data.nametags) do
        rows[#rows + 1] = { key = one.deposited, cells = {
            deposited = string.format('%d', one.deposited), multi = percent(one.multiplier),
        } }
    end
    return T.draw(frame, { name = 'nametags', notes = reader(), caption = 'Nametags deposited', rows = rows,
        columns = { { id = 'deposited', head = '# Deposited' }, { id = 'multi', head = 'Bonus Multi' } } })
end

return p
