-- Draws Weekly Battles' tasks and actions from the data IdleonWikiBot publishes.
--
-- The data lives at Module:WeeklyBattles/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:Weekly Battles Notes (see Template:TableNote).
--
-- p.tasks     every task: text, requirement
-- p.actions   one type's actions (type=ATTACK, BUFF or MISC), in the game's order

local data = mw.loadJsonData('Module:WeeklyBattles/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Weekly Battles Notes')
    return notes
end

function p.tasks(frame)
    local rows = {}
    for at, one in ipairs(data.tasks) do
        -- { is the task's level, the game's req_for50.
        rows[#rows + 1] = { key = tostring(at), cells = { task = T.text(one.text),
            description = T.text(one.requirement, { ['{'] = one.level and T.amount(one.level) }) } }
    end
    return T.draw(frame, { name = 'tasks', notes = reader(), class = 'wikitable mw-collapsible mw-collapsed',
        caption = 'List Of Possible Tasks',
        columns = { { id = 'task', head = 'Task' }, { id = 'description', head = 'Description' } }, rows = rows })
end

-- An action's amount: its base times the week's boss POW to its power.
local function amount(one)
    if not one.base then return nil end
    local pow = one.power == 1 and 'POW' or ('POW^' .. string.format('%.10g', one.power))
    return '{' .. string.format('%.10g', one.base) .. ' × ' .. pow .. '}'
end

-- The captions the wiki gives each type's table.
local CAPTIONS = { ATTACK = 'Attack', BUFF = 'Buff', MISC = 'Misc' }

function p.actions(frame)
    local wanted = frame.args.type
    local rows = {}
    for at, one in ipairs(data.actions) do
        if one.type == wanted then
            rows[#rows + 1] = { key = tostring(at), cells = { action = T.text(one.text, { ['{'] = amount(one) }) } }
        end
    end
    return T.draw(frame, { name = mw.ustring.lower(wanted or '') .. 'Actions', notes = reader(),
        caption = 'List Of Possible ' .. (CAPTIONS[wanted] or tostring(wanted)) .. ' Actions',
        columns = { { id = 'action', head = 'Action' } }, rows = rows })
end

return p
