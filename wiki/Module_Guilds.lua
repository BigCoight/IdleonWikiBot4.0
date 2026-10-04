-- Draws the guild bonuses from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Guilds/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Guilds Notes (see Template:TableNote).
--
-- p.bonuses   every guild bonus as a {{guildbonus}} box (its calculator);
--             raw=1 returns the calls unexpanded. The box's form is the name of
--             a calculator function in MediaWiki:Common.js; the game's own
--             function is drawn, and a bonus the game computes another way
--             (Bonus GP for small guilds, form=special1) keeps the wiki's.
-- p.summary   every guild bonus as one row: picture, name, most levels, effect
--             with its per-level fills, the bonus it needs first
-- p.tasks     kind=daily or weekly: the guild's tasks, with the GP each pays
-- p.giftbox   what a Guild Giftbox rolls; drawn on Guilds and on Guild Giftbox

local data = mw.loadJsonData('Module:Guilds/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

local function figure(value)
    return value and string.format('%.10g', value) or ''
end

-- The box's parameters, in the order the calls write them. A TableNote argument
-- named after one replaces it.
local PARAMS = { 'name', 'bonus', 'X1', 'X2', 'form', 'mlvl', 'gbR', 'gbRLvl', 'baseC', 'incC' }

function p.bonuses(frame)
    local notes = T.notes('Data:Guilds Notes')
    local out = {}
    for _, one in ipairs(data.bonuses) do
        local values = {
            -- The box fills { with its calculated value; the game writes some of
            -- these values as }, which the box would show as it stands.
            name = one.name, bonus = (one.text:gsub('}', '{')), X1 = figure(one.x1), X2 = figure(one.x2), form = one.form or '',
            mlvl = figure(one.maxLevel), gbR = one.needs, gbRLvl = one.needs and figure(one.needsLevel) or nil,
            baseC = figure(one.baseCost), incC = figure(one.costIncrease),
        }
        local note = notes.get('bonuses', one.name) or {}
        local call = { '{{guildbonus' }
        for _, param in ipairs(PARAMS) do
            local value = (note[param] and note[param] ~= '') and note[param] or values[param]
            if value then call[#call + 1] = param .. '=' .. value end
        end
        out[#out + 1] = table.concat(call, '\n|') .. '\n}}'
    end
    for _, line in ipairs(notes.problems('bonuses')) do out[#out + 1] = line end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

--- caption=: every guild bonus in the game's order. The effect is the text the
--- screen shows, its second line joined where it cuts the first; { is the bonus,
--- } the number the screen takes it from, ] the members it allows, each by level.
function p.summary(frame)
    local rows = {}
    for _, one in ipairs(data.bonuses) do
        local fill = {
            ['{'] = one.curve and PerLevel.text(one.curve) or nil,
            ['}'] = one.inverseCurve and PerLevel.text(one.inverseCurve) or nil,
            [']'] = one.membersCurve and PerLevel.text(one.membersCurve) or nil,
        }
        rows[#rows + 1] = { key = one.name, cells = {
            icon = '[[File:' .. one.name .. '.png|50px|link=]]', name = one.name, max = T.amount(one.maxLevel),
            effect = T.text(one.screenText or one.text, fill),
            needs = one.needs and (one.needs .. ', Level ' .. figure(one.needsLevel)) or 'None',
        } }
    end
    return T.draw(frame, { name = 'summary', notes = T.notes('Data:Guilds Notes'),
        class = 'wikitable sortable mw-collapsible', caption = frame.args.caption or 'Guild Bonuses', rows = rows,
        columns = { { id = 'icon', head = 'Icon', align = 'center' }, { id = 'name', head = 'Bonus', align = 'center' },
            { id = 'max', head = 'MaxLvl', align = 'center' }, { id = 'effect', head = 'Effect' },
            { id = 'needs', head = 'Req', align = 'center' } } })
end

--- kind=daily or weekly, caption=: the guild's tasks of that kind: task,
--- objective, the guild points it pays, and the wiki's notes and rotation.
function p.tasks(frame)
    local notes = T.notes('Data:Guilds Notes')
    local kind = frame.args.kind or 'daily'
    local rows = {}
    for _, one in ipairs(data.tasks) do
        if one.kind == kind then
            rows[#rows + 1] = { key = one.name, cells = {
                task = one.name, objective = T.amount(one.objective), gp = T.amount(one.gp),
                notes = '', rotates = '',
            } }
        end
    end
    -- Both kinds' rows marked as read: one page draws each kind in its own call.
    for _, one in ipairs(data.tasks) do notes.get('tasks', one.name) end
    return T.draw(frame, { name = 'tasks', notes = notes, class = 'wikitable sortable mw-collapsible',
        style = 'width:75%;', caption = frame.args.caption, rows = rows, columns = {
            { id = 'task', head = 'style="width:10%"|Task' }, { id = 'objective', head = 'style="width:5%"|Objective' },
            { id = 'gp', head = 'style="width:5%"|GP' }, { id = 'notes', head = 'style="width:20%"|Notes' },
            { id = 'rotates', head = 'style="width:5%"|Rotates' } } })
end

--- caption=: what a Guild Giftbox rolls, in the code's order: item type, item,
--- how many (a figure or a range), chance, and the wiki's notes.
function p.giftbox(frame)
    local rows = {}
    for at, one in ipairs(data.giftbox) do
        local many = one.quantity and (T.amount(one.quantity) .. 'x')
            or (T.amount(one.low) .. '~' .. T.amount(one.high) .. 'x')
        rows[#rows + 1] = { key = at, cells = {
            type = one.type or '', item = '{{ItemDisplay|' .. one.item .. '}}', quantity = many,
            chance = T.chance(one.chance), note = '',
        } }
    end
    return T.draw(frame, { name = 'giftbox', notes = T.notes('Data:Guilds Notes'), class = 'wikitable sortable mw-collapsible',
        caption = frame.args.caption or 'Guild Giftboxes', rows = rows, columns = {
            { id = 'type', head = 'Item Type' }, { id = 'item', head = 'Name' }, { id = 'quantity', head = 'Quantity' },
            { id = 'chance', head = 'Chance' }, { id = 'note', head = 'Notes' } } })
end

return p
