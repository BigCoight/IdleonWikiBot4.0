-- Draws the Rift's challenges and bonuses from the data IdleonWikiBot publishes.
--
-- The data lives at Module:TheRift/data.json and is written by the bot from the
-- game's own lists and rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:The Rift Notes (see Template:TableNote).
--
-- p.challenges  every Rift level: its monster, base health and task
-- p.bonuses     every Rift bonus: the level it opens at, its picture, name and
--               the Rift screen's description

local data = mw.loadJsonData('Module:TheRift/data.json')
local T = require('Module:GameTable')

local p = {}

local NOTES = 'Data:The Rift Notes'

-- A task as the challenge list shows it: the game's sentences without the one
-- reporting the player's progress (the one holding `{`), in title case.
local function task(text)
    local kept = {}
    for sentence in mw.text.gsplit((text:gsub('%s*@%s*', ' ')), '%.%s+') do
        sentence = mw.text.trim(sentence)
        if sentence ~= '' and not sentence:find('{', 1, true) then kept[#kept + 1] = sentence end
    end
    local said = table.concat(kept, '. ')
    if said ~= '' and not said:find('[%.!]$') then said = said .. '.' end
    -- A count of five digits or more is grouped (200,000).
    local lang = mw.language.getContentLanguage()
    said = said:gsub('%d%d%d%d%d+', function(n) return lang:formatNum(tonumber(n)) end)
    return T.name(said)
end

-- A bonus's picture, or nothing where the wiki has none yet.
local function icon(bonus)
    local file = mw.title.makeTitle('File', 'Rift Bonus ' .. string.format('%d', bonus) .. '.png')
    return (file and file.file and file.file.exists) and ('[[' .. file.prefixedText .. ']]') or ''
end

function p.challenges(frame)
    local rows = {}
    for _, one in ipairs(data.challenges) do
        rows[#rows + 1] = { key = one.level, cells = {
            level = string.format('%d', one.level),
            picture = '[[File:' .. one.monster .. ' Idle.gif|40px]]',
            name = '[[' .. one.monster .. ']]',
            health = T.amount(one.health),
            task = task(one.task),
        } }
    end
    return T.draw(frame, { name = 'challenges', notes = T.notes(NOTES), class = 'mw-collapsible wikitable mw-collapsed',
        rows = rows, columns = { { id = 'level', head = 'Level' }, { id = 'picture', head = 'colspan=2 | Enemy' },
            { id = 'name' }, { id = 'health', head = 'Base HP' }, { id = 'task', head = 'Task' } } })
end

function p.bonuses(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for _, one in ipairs(data.bonuses) do
        local note = notes.get('bonuses', one.name) or {}
        local link = note.link and ('[[' .. note.link .. '|' .. one.name .. ']]') or one.name
        local text = one.description and T.text(one.description) or ''
        -- A table under the text (a mastery's levels) must start a line of its own.
        if note.after and note.after ~= '' then
            text = text .. (note.after:sub(1, 1) == '{' and '\n' or '<br>') .. note.after
        end
        rows[#rows + 1] = { key = one.name, cells = {
            level = string.format('%d', one.opensAt),
            icon = icon(one.bonus),
            bonus = link,
            description = text,
        } }
    end
    return T.draw(frame, { name = 'bonuses', notes = notes, class = 'mw-collapsible wikitable',
        caption = 'List of Bonuses', rows = rows, columns = { { id = 'level', head = 'Unlock Level' },
            { id = 'icon', head = 'Icon' }, { id = 'bonus', head = 'Bonus' }, { id = 'description', head = 'Description' } } })
end

return p
