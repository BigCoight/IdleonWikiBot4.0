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
    local out = {
        '{|class="wikitable sortable mw-collapsible' .. collapsed .. '" style="width:100%;"',
        '|+class="nowrap"|' .. caption,
        '! Wave\n! Enemy 1\n! Enemy 2\n! Enemy 3\n! Enemy 4',
    }
    local total = 0
    for number, wave in ipairs(one.waves) do
        local monsters = merged(wave)
        local lines = math.max(1, math.ceil(#monsters / 4))
        out[#out + 1] = '|-'
        out[#out + 1] = '|align="center"' .. (lines > 1 and (' rowspan="' .. lines .. '"') or '') ..
            '|' .. number
        for at = 1, lines * 4 do
            local monster = monsters[at]
            if monster then total = total + monster.count end
            out[#out + 1] = '|' .. (monster and enemy(notes, monster.enemy, monster.count) or '')
            if at % 4 == 0 and at < lines * 4 then out[#out + 1] = '|-' end
        end
    end
    out[#out + 1] = '|-\n|align="center"|Total\n|[[File:' .. one.name .. '_Colosseum.png]] x ' ..
        T.amount(total) .. '\n|\n|\n|'
    out[#out + 1] = '|}'
    for _, line in ipairs(notes.problems('enemies')) do out[#out + 1] = line end
    return frame:preprocess(table.concat(out, '\n'))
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
    local out = { '{| style="min-width:300px;"' }
    for at, chest in ipairs(chests) do
        local note = notes.get('chests', chest.chest) or {}
        local name = (note.name and note.name ~= '') and note.name or chest.chest
        if at > 1 then out[#out + 1] = '|-' end
        out[#out + 1] = '|[[file:' .. name .. '.png|50px]]||\'\'\'' .. T.amount(chest.score) ..
            '\'\'\'||' .. (ORDINALS[chest.order + 1] or tostring(chest.order + 1)) ..
            ' [[#' .. name .. '|' .. name .. ']]' .. (note.mark or '')
    end
    out[#out + 1] = '|}'
    for _, line in ipairs(notes.problems('chests')) do out[#out + 1] = line end
    return frame:preprocess(table.concat(out, '\n'))
end

return p
