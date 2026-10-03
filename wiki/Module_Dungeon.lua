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
-- p.frogParts the Gazebo's frog parts: source, summons and drop chance
-- p.grandfroggers each Grandfrogger summoning stage's ingredients
-- p.summonItems stage=: one stage's ingredients, for its Grandfrogger's page
-- p.keychains tier=: one keychain tier's bonuses at their three levels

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

-- A dungeon monster linked by its page: the wiki's name where the notes give one.
local function monster(notes, name)
    if not name then return '&mdash;' end
    local note = notes.get('enemies', name) or {}
    return '[[' .. ((note.name and note.name ~= '') and note.name or name) .. ']]'
end

-- Grandfrog's Gazebo's frog parts: each part, the monster that drops it and
-- the chance, and the monster it summons.
function p.frogParts(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for _, one in ipairs(data.frogParts) do
        rows[#rows + 1] = { key = string.format('%d', one.part), cells = {
            image = '[[File:' .. one.item .. '.png]]', name = '[[' .. one.item .. ']]', description = one.description,
            source = monster(notes, one.source), summons = monster(notes, one.summons), chance = T.chance(one.chance),
        } }
    end
    return T.draw(frame, { name = 'frogParts', notes = notes, form = 'table', caption = 'Frog Parts', rows = rows, columns = {
        { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' }, { id = 'description', head = 'Description' },
        { id = 'source', head = 'Source' }, { id = 'summons', head = 'Summons' }, { id = 'chance', head = 'Drop chance' } } })
end

-- Each summoning stage's ingredients; the Grandfrogger it summons is the
-- wiki's name for the stage, on the notes.
function p.grandfroggers(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for _, one in ipairs(data.grandfroggers) do
        local stage = string.format('%d', one.stage)
        local named = (notes.get('grandfroggers', stage) or {}).boss or ('Stage ' .. stage)
        local lines = {}
        for _, part in ipairs(one.ingredients) do lines[#lines + 1] = '* ' .. part.item .. ' x' .. T.amount(part.count) end
        rows[#rows + 1] = { key = stage, cells = {
            image = '[[File:' .. named .. ' Idle.gif|72px]]', boss = '[[' .. named .. ']]', parts = '\n' .. table.concat(lines, '\n'),
        } }
    end
    return T.draw(frame, { name = 'grandfroggers', notes = notes, form = 'table', caption = 'Summoning Grandfrogger',
        rows = rows, columns = { { id = 'image', head = 'Image' }, { id = 'boss', head = 'Boss' }, { id = 'parts', head = 'Ingredients' } } })
end

-- One summoning stage's ingredients (stage=, from 0), for its Grandfrogger's page.
function p.summonItems(frame)
    local stage = tonumber(frame.args.stage)
    local rows = {}
    for _, one in ipairs(data.grandfroggers) do
        if one.stage == stage then
            for _, part in ipairs(one.ingredients) do
                rows[#rows + 1] = { key = part.item, cells = { item = '{{ItemDisplay|' .. part.item .. '}} ' .. T.amount(part.count) .. 'x' } }
            end
        end
    end
    return T.draw(frame, { name = 'summonItems', form = 'table', class = 'wikitable mw-collapsible', style = 'margin:left',
        caption = 'Items needed to summon ' .. mw.title.getCurrentTitle().text, rows = rows,
        columns = { { id = 'item', head = 'Items Needed' } } })
end

-- One keychain tier's bonuses (tier=1, 2 or 3): each bonus its keychains roll,
-- at its low, medium and high level.
function p.keychains(frame)
    local tier = tonumber(frame.args.tier) or 1
    local rows = {}
    for _, one in ipairs(data.keychains) do
        if one.tier == tier then
            for _, bonus in ipairs(one.bonuses) do
                rows[#rows + 1] = { key = bonus.bonus, cells = {
                    bonus = bonus.bonus, low = T.amount(bonus.levels[1]), medium = T.amount(bonus.levels[2]), high = T.amount(bonus.levels[3]),
                } }
            end
        end
    end
    return T.draw(frame, { name = 'keychains' .. string.format('%d', tier), form = 'table',
        caption = 'Tier ' .. string.format('%d', tier) .. ' Keychains', rows = rows, columns = {
            { id = 'bonus', head = 'Bonus' }, { id = 'low', head = 'Low' }, { id = 'medium', head = 'Medium' }, { id = 'high', head = 'High' } } })
end

return p