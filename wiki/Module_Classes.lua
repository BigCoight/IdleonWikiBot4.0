-- Draws the classes' tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Classes/data.json and is written by the bot from the
-- game's own lists and rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. What the game does not
-- state is on Data:Classes Notes.
--
-- p.family         the Family screen's bonuses, in its order: each class's bonus
--                  as its curve, lv being the class level past the level it
--                  counts from
-- p.breakpoints    one class's (class=) family bonus breakpoints: the class
--                  level at which it first reaches each whole point
-- p.arcaneCrystal  the Arcane Cultist crystal's multiplier steps and the kills
--                  on the map each needs
-- p.masters        each master class's task, as the Inner Voice sets it

local data = mw.loadJsonData('Module:Classes/data.json')
local T = require('Module:GameTable')

local p = {}

local notes
local function reader()
    notes = notes or T.notes('Data:Classes Notes')
    return notes
end

-- A number as the curves write it: whole where it is whole.
local function plain(value)
    if value == math.floor(value) then return string.format('%d', value) end
    return tostring(value)
end

-- A family bonus's curve, as every generated table writes one, in the
-- per-level braces. lv is the class level past the one the bonus counts from.
--
-- Module:PerLevel writes the three kinds, so the row's level box (the class
-- level) computes them; the bonus counts the level less `from`, its offset.
local PerLevel = require('Module:PerLevel')

local function curve(one)
    local x1, x2 = plain(one.x1), plain(one.x2)
    if one.form == 'decay' or one.form == 'decayMulti' or one.form == 'intervalAdd' then
        return "'''" .. PerLevel.text({ kind = one.form, x1 = one.x1, x2 = one.x2, offset = -(one.from or 0) }) .. "'''"
    end
    return "'''(" .. x1 .. '/' .. x2 .. ' ' .. one.form .. ")'''"
end

function p.family(frame)
    local rows = {}
    for _, one in ipairs(data.family) do
        rows[#rows + 1] = { key = one.class, cells = {
            class = '{{ClassIcon|' .. one.class .. '|size=38}}',
            bonus = T.text(one.text, { ['{'] = curve(one) }, 'Classes Family'),
            from = string.format('%d', one.from),
        } }
    end
    return T.draw(frame, { name = 'family', notes = reader(), class = 'wikitable mw-collapsible',
        style = 'margin:0; min-width:65%;', rows = rows, columns = {
            { id = 'class', head = 'Class' }, { id = 'bonus', head = 'Family Bonus' },
            { id = 'from', head = 'Counts From Lv' } } })
end

function p.breakpoints(frame)
    local class = frame.args.class or mw.title.getCurrentTitle().text
    local points = data.breakpoints[class]
    if not points then
        return '<span class="error">Module:Classes: class=' .. mw.text.nowiki(class) .. ' has no family bonus breakpoints</span>'
    end
    local rows = {}
    for _, one in ipairs(points) do
        rows[#rows + 1] = { key = one.points, cells = {
            points = string.format('%d', one.points), level = T.amount(one.level),
        } }
    end
    return T.draw(frame, { name = 'breakpoints', notes = reader(), class = 'wikitable mw-collapsible',
        caption = 'Breakpoints', perRow = tonumber(frame.args.perRow) or 2, rows = rows, columns = {
            { id = 'points', head = 'Points' }, { id = 'level', head = 'Level' } } })
end

function p.arcaneCrystal(frame)
    local rows, before = {}, 0
    for _, one in ipairs(data.arcaneCrystal) do
        rows[#rows + 1] = { key = one.kills, cells = {
            bonus = string.format('%.3fx', one.multiplier),
            diff = T.amount(one.kills - before), total = T.amount(one.kills),
        } }
        before = one.kills
    end
    -- Any kill count, past the listed steps too, from the bot's formula.
    local box = data.arcaneCrystalFormula and T.atLevel({ name = 'arcaneCrystal', label = 'Kills', min = 0,
        outputs = { { label = 'Bonus', formula = data.arcaneCrystalFormula } } }) or ''
    return box .. T.draw(frame, { name = 'arcaneCrystal', notes = reader(), class = 'wikitable mw-collapsible',
        caption = frame.args.caption or 'Required Kills To Level Up Bonus', rows = rows, columns = {
            { id = 'bonus', head = 'Bonus' }, { id = 'diff', head = 'Kills Diff.' }, { id = 'total', head = 'Total Kills' } } })
end

function p.masters(frame)
    local rows = {}
    for _, one in ipairs(data.masters) do
        local master = one.master or one.class
        rows[#rows + 1] = { key = master, cells = {
            class = '[[File:' .. master .. '.png|32px|link=]] [[' .. master .. ']]',
            voice = T.text(one.line), task = '', notes = '',
        } }
    end
    return T.draw(frame, { name = 'masters', notes = reader(), caption = 'All Tasks', rows = rows, columns = {
        { id = 'class', head = 'Class' }, { id = 'voice', head = 'The Inner Voice' },
        { id = 'task', head = 'Task' }, { id = 'notes', head = 'Notes' } } })
end

return p
