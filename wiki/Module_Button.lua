-- Draws The Button's presses from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Button/data.json and is written by the bot from the
-- game's own lists and rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own words live
-- on Data:Button Notes (see Template:TableNote): a task's text where the
-- wiki corrects the game's, and the names the wiki gives the bonuses.
--
-- p.presses  presses from= to= (default 1 to 100): the press, its task with the
--            requirement filled in, and the bonus the press adds

local data = mw.loadJsonData('Module:Button/data.json')
local T = require('Module:GameTable')

local p = {}

--- Every task and bonus index marked as read, so a note on either is reported
--- only when it names none.
local function readAll(notes)
    for at = 0, #data.tasks - 1 do notes.get('tasks', at) end
    for at = 0, #data.bonuses - 1 do notes.get('bonuses', at) end
end

--- What one press adds: `}x Res. XP` (a multiplier) is written `+0.02× Res. XP`,
--- `+{% Class XP` is written `+5% Class XP`; a note's `name` replaces the name.
local function bonus(notes, index)
    local one = data.bonuses[index + 1]
    local head, name = one.label:match('^(%S+)%s+(.*)$')
    local note = notes.get('bonuses', index) or {}
    if head:find('}', 1, true) then
        head = '+' .. T.amount(one.perPress / 100) .. '×'
    else
        head = head:gsub('{', function() return T.amount(one.perPress) end)
    end
    return head .. ' ' .. (note.name and note.name ~= '' and note.name or name)
end

function p.presses(frame)
    local from = tonumber(frame.args.from) or 1
    local to = tonumber(frame.args.to) or (from + 99)
    local notes = T.notes('Data:Button Notes')
    readAll(notes)
    local rows = {}
    for _, one in ipairs(data.presses) do
        if one.press >= from and one.press <= to then
            local task = notes.get('tasks', one.task) or {}
            local text = task.text and task.text ~= '' and task.text or data.tasks[one.task + 1].text
            rows[#rows + 1] = { key = one.press, cells = {
                press = tostring(one.press),
                task = T.text(text, { ['{'] = T.amount(one.requirement) }),
                bonus = bonus(notes, one.bonus),
            } }
        end
    end
    local out = T.draw(frame, { name = 'presses', notes = notes,
        class = frame.args.class or 'wikitable mw-collapsible', style = 'text-align:center',
        columns = { { id = 'press', head = 'Button Press #' }, { id = 'task', head = 'Description' },
            { id = 'bonus', head = 'Bonus' } }, rows = rows })
    if from == 1 then
        for _, name in ipairs({ 'tasks', 'bonuses' }) do
            for _, line in ipairs(notes.problems(name)) do out = out .. '\n' .. line end
        end
    end
    return out
end

return p
