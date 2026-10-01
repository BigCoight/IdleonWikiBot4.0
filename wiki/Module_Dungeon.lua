-- Draws the dungeon pages' monsters, rooms and jobs from the data IdleonWikiBot
-- publishes.
--
-- The data lives at Module:Dungeon/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own words live on
-- Data:Dungeon Notes (see Template:TableNote): a monster's page where it is not
-- the game's name, a room's Pass and Wazam, a job's notes.
--
-- p.enemies  names=<the game's names, comma-separated>: a {{DungeonEnemy}} each
-- p.rooms    rooms=<room numbers, comma-separated>, caption=: the rooms' goals,
--            and what passes and wazams each
-- p.jobs     caption=: every job, its amount, and the editors' notes

local data = mw.loadJsonData('Module:Dungeon/data.json')
local T = require('Module:GameTable')

local p = {}

local NOTES = 'Data:Dungeon Notes'

local function number(value)
    return string.format('%.10g', value)
end

local function list(text)
    local out = {}
    for one in mw.text.gsplit(text or '', ',', true) do
        one = mw.text.trim(one)
        if one ~= '' then out[#out + 1] = one end
    end
    return out
end

--- The goal as a table shows it: the game's text without the running counter
--- its screen ends with ("{s left.", "It has }m to go.", "}% coverage."), and
--- any mark left in it written X.
local function goal(text)
    local sentences = {}
    for sentence in mw.ustring.gmatch(text, '[^%.!%?]+[%.!%?]*') do
        sentences[#sentences + 1] = mw.text.trim(sentence)
    end
    while #sentences > 1 and sentences[#sentences]:find('[{}%[%]]') do
        table.remove(sentences)
    end
    return (table.concat(sentences, ' '):gsub('[{}%[%]]', 'X'))
end

function p.enemies(frame)
    local notes = T.notes(NOTES)
    local by = {}
    for _, one in ipairs(data.enemies) do
        by[one.name] = one
        notes.get('enemies', one.name)
    end
    local out = {}
    for _, name in ipairs(list(frame.args.names)) do
        local one = by[name]
        if not one then error('Module:Dungeon: no dungeon monster ' .. name) end
        local note = notes.get('enemies', name) or {}
        local args = {
            name = (note.name and note.name ~= '') and note.name or one.name,
            hp = number(one.health), dcred = number(one.credits), fcred = number(one.flurboCredits),
            itemdr = number(one.itemChance), coins = number(one.coins),
        }
        if one.damage > 0 then args.dmg = number(one.damage) end
        -- A chance of 0 is not drawn: the infobox would show a card nobody gets.
        if one.cardChance and one.cardChance > 0 then args.cdc = number(one.cardChance) end
        out[#out + 1] = frame:expandTemplate { title = 'DungeonEnemy', args = args }
    end
    for _, line in ipairs(notes.problems('enemies')) do out[#out + 1] = line end
    return table.concat(out, '\n')
end

local function score(value)
    if value == nil then return '&mdash;' end
    return 'Score ' .. T.amount(value) .. '+'
end

function p.rooms(frame)
    local notes = T.notes(NOTES)
    local by = {}
    for _, one in ipairs(data.rooms) do
        by[tostring(one.room)] = one
        notes.get('rooms', one.room)
    end
    local rows = {}
    for _, number in ipairs(list(frame.args.rooms)) do
        local one = by[number]
        if not one then error('Module:Dungeon: no room ' .. number) end
        rows[#rows + 1] = { key = one.room, cells = {
            image = '[[File:Dung2Map' .. one.room .. '.png|center|link=]]',
            room = goal(one.text), pass = score(one.pass), wazam = score(one.wazam),
        } }
    end
    return T.draw(frame, { name = 'rooms', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = ' Img ' }, { id = 'room', head = ' Room ' },
            { id = 'pass', head = ' style="width:25%" | Pass ' },
            { id = 'wazam', head = ' style="width:25%" | Wazam' } }, rows = rows })
end

function p.jobs(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for _, one in ipairs(data.jobs) do
        rows[#rows + 1] = { key = one.job, cells = {
            icon = '[[File:Dung3Job' .. one.job .. '.png]]',
            text = goal(one.text), required = T.amount(one.required),
        } }
    end
    return T.draw(frame, { name = 'jobs', notes = notes, caption = frame.args.caption,
        columns = { { id = 'icon', head = ' Icon ' }, { id = 'text', head = ' Job Description ' },
            { id = 'required', head = ' Req Amt ' }, { id = 'note', head = ' Notes' } }, rows = rows })
end

return p