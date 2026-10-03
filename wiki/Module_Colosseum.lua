-- Draws a colosseum's waves and chest scores from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Colosseum/data.json and is written by the bot from
-- the game's own lists and code. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation. The wiki's own words
-- live on Data:Colosseum Notes (see Template:TableNote): what each chest is
-- called, and a monster's cell where the wiki has no page for it.
--
-- p.waves       name=<colosseum>, caption=, collapsed=: every wave, a monster's
--               groups added up, four to a line; then the total
-- p.thresholds  name=<colosseum>: every chest in the order its score comes

local data = mw.loadJsonData('Module:Colosseum/data.json')
local T = require('Module:GameTable')

local p = {}

local ORDINALS = { 'First', 'Second', 'Third', 'Fourth', 'Fifth' }

local function arena(name)
    for _, one in ipairs(data.colosseums) do
        if one.name == name then return one end
    end
    error('Module:Colosseum: no colosseum ' .. tostring(name))
end

--- A wave's monsters, each once, in the order they first come, their groups added.
local function merged(wave)
    local order, count = {}, {}
    for _, group in ipairs(wave) do
        if not count[group.enemy] then
            order[#order + 1] = group.enemy
            count[group.enemy] = 0
        end
        count[group.enemy] = count[group.enemy] + group.count
    end
    local out = {}
    for _, enemy in ipairs(order) do out[#out + 1] = { enemy = enemy, count = count[enemy] } end
    return out
end

--- A monster's cell: {{Enemy}}, or the text a note gives in its place
--- (`enemies|<name>|shown=`), for a monster the wiki has no page or picture for.
local function enemy(notes, name, count)
    local note = notes.get('enemies', name) or {}
    local shown = (note.shown and note.shown ~= '') and note.shown or ('{{Enemy|' .. name .. '}}')
    return shown .. ' x ' .. T.amount(count)
end

function p.waves(frame)
    local one = arena(frame.args.name)
    local notes = T.notes('Data:Colosseum Notes')
    -- Every colosseum's monsters marked as read, so a note on a monster of
    -- another colosseum is not reported here as matching none.
    for _, other in ipairs(data.colosseums) do
        for _, wave in ipairs(other.waves) do
            for _, group in ipairs(wave) do notes.get('enemies', group.enemy) end
        end
    end
    local caption = frame.args.caption or (one.name .. ' Colosseum Waves')
    local collapsed = (frame.args.collapsed or '') ~= '' and ' mw-collapsed' or ''
    -- Four monsters a row, as the waves screen lists them; a wave of more stacks
    -- the rest under them in the same columns.
    local rows, total = {}, 0
    for number, wave in ipairs(one.waves) do
        local cells = { wave = string.format('%d', number) }
        for at, monster in ipairs(merged(wave)) do
            total = total + monster.count
            local id = 'enemy' .. ((at - 1) % 4 + 1)
            local shown = enemy(notes, monster.enemy, monster.count)
            cells[id] = cells[id] and (cells[id] .. '<br>' .. shown) or shown
        end
        rows[#rows + 1] = { key = string.format('%d', number), cells = cells }
    end
    rows[#rows + 1] = { key = 'Total', cells = { wave = 'Total',
        enemy1 = '[[File:' .. one.name .. '_Colosseum.png]] x ' .. T.amount(total) } }
    return T.draw(frame, { name = 'enemies', notes = notes, form = 'table', caption = caption,
        class = 'wikitable sortable mw-collapsible' .. collapsed, style = 'width:100%;', rows = rows, columns = {
            { id = 'wave', head = 'Wave', align = 'center' }, { id = 'enemy1', head = 'Enemy 1' },
            { id = 'enemy2', head = 'Enemy 2' }, { id = 'enemy3', head = 'Enemy 3' }, { id = 'enemy4', head = 'Enemy 4' } } })
end

function p.thresholds(frame)
    local one = arena(frame.args.name)
    local notes = T.notes('Data:Colosseum Notes')
    local chests = {}
    for _, chest in ipairs(one.chests) do chests[#chests + 1] = chest end
    -- By score; a tie keeps the game's kinds in order (ChestA before ChestB).
    table.sort(chests, function(a, b)
        if a.score ~= b.score then return a.score < b.score end
        if a.chest ~= b.chest then return a.chest < b.chest end
        return a.order < b.order
    end)
    local rows = {}
    for _, chest in ipairs(chests) do
        local note = notes.get('chests', chest.chest) or {}
        local name = (note.name and note.name ~= '') and note.name or chest.chest
        rows[#rows + 1] = { key = chest.chest .. ' ' .. string.format('%d', chest.order), cells = {
            chest = '[[file:' .. name .. '.png|50px]]', score = "'''" .. T.amount(chest.score) .. "'''",
            reward = (ORDINALS[chest.order + 1] or tostring(chest.order + 1)) .. ' [[#' .. name .. '|' .. name .. ']]' ..
                (note.mark or ''),
        } }
    end
    return T.draw(frame, { name = 'chests', notes = notes, form = 'table', head = false, title = false,
        style = 'min-width:300px;', rows = rows, columns = {
            { id = 'chest', head = 'Chest' }, { id = 'score', head = 'Score' }, { id = 'reward', head = 'Reward' } } })
end

return p