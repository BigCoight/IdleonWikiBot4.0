-- Draws Weekly Battles' tasks and actions from the data IdleonWikiBot publishes.
--
-- The data lives at Module:WeeklyBattles/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:Weekly Battles Notes (see Template:TableNote).
--
-- p.tasks     every task: text, requirement
-- p.actions   one type's actions (type=ATTACK, BUFF or MISC), in the game's order
-- p.bosses    every boss as its {{WeeklyBoss}} box, one tab each
-- p.trophies  the Trophies each difficulty pays
-- p.ui        the shop's UI skins, {{UI/row}} each
-- p.items     the shop's items: item, Trophy price, description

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

-- {{WeeklyBoss/Req}}'s keys, by the task's place in the game's list from 0:
-- a to w, then y and z. The template has no x; its keys name the Req Icon pictures.
local REQUIREMENT_KEYS = 'abcdefghijklmnopqrstuvwyz'

--- The Trophies each difficulty pays, and under it the Equinox clouds that
--- add to every payment.
function p.trophies(frame)
    local trophies = data.trophies
    if not trophies then return '' end
    -- One row: each difficulty a column.
    local columns, cells = {}, {}
    for at, amount in ipairs(trophies.perDifficulty) do
        columns[#columns + 1] = { id = 'd' .. at, head = ({ '1st', '2nd', '3rd' })[at] or (at .. 'th') }
        cells['d' .. at] = T.amount(amount)
    end
    local out = T.draw(frame, { name = 'trophies', form = 'table', title = false, style = 'text-align:center',
        rows = { { key = 1, cells = cells } }, columns = columns })
    local clouds = {}
    for _, one in ipairs(trophies.clouds) do clouds[#clouds + 1] = "''" .. one.challenge .. "''" end
    if #clouds > 0 then
        out = out .. '\n<small>Each of these Equinox clouds adds ' .. trophies.clouds[1].reward:lower() ..
            ': ' .. table.concat(clouds, '; ') .. '.</small>'
    end
    return out
end

--- Every boss as its {{WeeklyBoss}} box, one tab each.
function p.bosses(frame)
    local tabs = {}
    for _, one in ipairs(data.bosses) do
        local requires = {}
        for _, at in ipairs(one.requires) do
            requires[#requires + 1] = '{{WeeklyBoss/Req|' .. REQUIREMENT_KEYS:sub(at + 1, at + 1) .. '}}'
        end
        tabs[#tabs + 1] = one.name .. '={{WeeklyBoss|name=' .. one.name .. '\n|requirements=' ..
            -- Plain figures: the box computes each difficulty's health from them.
            table.concat(requires) .. '\n|health=' .. string.format('%.10g', one.health) .. '\n|healthmulti=' ..
            string.format('%.10g', one.healthMulti) .. '\n}}'
    end
    return frame:extensionTag('tabber', '|-|' .. table.concat(tabs, '\n|-|'))
end

--- The shop's UI skins, each with its preview on hover ({{UI/row}}). A row
--- the game does not sell is the wiki's: a note `ui|before <name>|raw=`.
function p.ui(frame)
    local out = { '{{UI/header}}' }
    local notes = reader()
    for _, one in ipairs(data.shop) do
        if one.section == 'UI' then
            local before = notes.get('ui', 'before ' .. one.name)
            if before and before.raw and before.raw ~= '' then out[#out + 1] = before.raw end
            out[#out + 1] = '{{UI/row|' .. one.name .. '|' .. T.amount(one.cost) .. '}}'
        end
    end
    out[#out + 1] = '|}'
    for _, line in ipairs(notes.problems('ui')) do out[#out + 1] = line end
    return frame:preprocess(table.concat(out, '\n'))
end

--- Which item a week's pick can be, by progress: a collapsed list, a line per
--- level, each item's picture with its chance on hover. The game raises the
--- level with each town whose kills left to advance reach 0.
local function picked(levels)
    local lines = {}
    local first = levels[2] and levels[2].map
    for _, level in ipairs(levels) do
        local icons = {}
        for _, one in ipairs(level.items) do
            icons[#icons + 1] = '[[File:' .. one.item .. '.png|24px|link=' .. one.item .. '|' .. one.item ..
                ' (' .. string.format('%.3g', one.chance * 100) .. '%)]]'
        end
        local when = level.map and ("From '''" .. level.map .. "'''")
            or (first and ("Before '''" .. first .. "'''") or 'At first')
        lines[#lines + 1] = when .. ': ' .. table.concat(icons, ' ')
    end
    return '<div class="mw-collapsible mw-collapsed"><small>Which type, by progress</small>' ..
        '<div class="mw-collapsible-content">' .. table.concat(lines, '<br>') .. '</div></div>'
end

--- The shop's items: item, Trophy price, the game's text; a note's `also` is
--- a line under the text, and an item the week picks lists what it can be.
function p.items(frame)
    local notes = reader()
    local rows = {}
    for _, one in ipairs(data.shop) do
        if one.section == 'Items' then
            local note = notes.get('items', one.name) or {}
            local text = T.text(one.text)
            if note.also and note.also ~= '' then text = text .. "<br>''" .. note.also .. "''" end
            local picks = data.picks[one.internal]
            if picks then text = text .. picked(picks) end
            rows[#rows + 1] = { key = one.name, cells = {
                item = one.item and ('{{ItemDisplay|' .. one.item .. '}}') or one.name,
                price = T.amount(one.cost) .. 'x {{Icons|Trophie|text=Trophies}}',
                text = text,
            } }
        end
    end
    return T.draw(frame, { name = 'items', notes = notes, caption = frame.args.caption or 'Item Rewards',
        columns = { { id = 'item', head = 'Item' }, { id = 'price', head = 'Price' },
            { id = 'text', head = 'Description' } }, rows = rows })
end

return p
