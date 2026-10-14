-- Reads the NPC data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:NPC/data.json and is written by the bot from the
-- game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- p.store   emits one NPCStore per NPC. Data:NPCs calls this, and that is
--           what fills the NPCData table.
-- p.count   how many NPCs the data holds, for a page that wants to say.
-- p.card    the cards an NPC hands over at the first meeting, for
--           Template:NPCInfobox/Box; empty for every other NPC.
-- p.world, p.area, p.kind
--           an infobox field: the editor's override from the NPC's
--           {{NPCNote}} (the NPCNotes table) where one is set, else the
--           bot's value, for Template:NPCInfobox/Box. An override is marked.
-- p.plain   the same value with no link or mark.
-- p.description
--           the page's search summary (#seo): where the NPC stands and how many
--           quests it gives, an NPCNote's MapLocation standing over the bot's.
-- p.questPage
--           a Quests subpage: the world's NPCs with quests, under a heading per
--           map they stand on, in the game's map order; each NPC's name shows
--           its map on hover, then its quest table, closed.

local data = mw.loadJsonData('Module:NPC/data.json')
local T = require('Module:GameTable')
-- Module:Area's own lookup: a location it does not know is not an area (the
-- Tutorial), and is written as plain text, not drawn as an {{Area}}.
local Area = require('Module:Area')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

function p.store(frame)
    local out = {}
    for _, one in ipairs(data.npcs) do
        out[#out + 1] = table.concat({
            '{{NPCStore',
            '|name=', value(one.name),
            '|nameKey=', value(one.nameKey),
            '|internal=', value(one.internalName),
            '|world=', value(one.world),
            '|location=', value(one.location),
            '|kind=', value(one.kind),
            '|questCount=', value(one.questCount),
            '|dialogueLines=', value(one.dialogueLines),
            '|birthWeight=', value(one.birthWeight),
            '|starSign=', value(one.starSign),
            '|mothersMaidenName=', value(one.mothersMaidenName),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- Counted with ipairs: `#` on a `mw.loadJsonData` table is 0.
function p.count()
    local n = 0
    for _ in ipairs(data.npcs) do n = n + 1 end
    return n
end

-- The NPCNotes column each infobox field reads its override from.
local OVERRIDE = { World = 'World', MapLocation = 'MapLocation', NPCType = 'NPCType' }

-- The number Worlds titles each world's section with.
local WORLD_NUMBER = {
    ['Blunder Hills'] = 1, ['Yum-Yum Desert'] = 2, ['Frostbite Tundra'] = 3,
    ['Hyperion Nebula'] = 4, ["Smolderin' Plateau"] = 5, ['Spirited Valley'] = 6,
    ['Shimmerfin Deep'] = 7,
}

--- The editor's override for one field, or nil. An apostrophe cannot reach a
--- Cargo query, so the name is matched with LIKE, `_` standing for it.
local function override(name, field)
    local column = OVERRIDE[field]
    if not column or name == '' then return nil end
    local rows = mw.ext.cargo.query('NPCNotes', column .. '=Value',
        { where = 'Npc LIKE "' .. name:gsub("'", '_') .. '" AND ' .. column .. ' <> ""',
          limit = '1' })
    local got = rows[1] and mw.text.trim(rows[1].Value or '') or ''
    if got == '' then return nil end
    return got
end

--- The value an infobox field shows, and the mark an override carries.
local function shown(frame)
    local name = mw.text.trim(frame.args[1] or '')
    local field = mw.text.trim(frame.args[2] or '')
    local bot = mw.text.trim(frame.args[3] or '')
    local mine = override(name, field)
    if not mine or mine == bot then return bot, '' end
    local said = bot ~= '' and ('The game data gives ' .. bot .. '.') or 'The game data gives none.'
    return mine, frame:expandTemplate { title = 'Tooltip', args = {
        'Set by an editor in this NPC\'s NPCNote. ' .. said, '*', nospace = 'yes' } }
end

function p.world(frame)
    local value, mark = shown(frame)
    if value == '' then return '' end
    local n = WORLD_NUMBER[value]
    return string.format('[[Worlds#World %s - %s|%s]]', n or '?', value, value) .. mark
end

-- Several maps are written "A, B"; each is its own {{Area}} link.
function p.area(frame)
    local value, mark = shown(frame)
    if value == '' then return '' end
    local links = {}
    for one in mw.text.gsplit(value, ',%s*') do
        if one ~= '' then
            links[#links + 1] = Area.find(one) and frame:expandTemplate { title = 'Area', args = { one } } or one
        end
    end
    return table.concat(links, '<br>') .. mark
end

function p.kind(frame)
    local value, mark = shown(frame)
    return value .. mark
end

function p.plain(frame)
    return (shown(frame))
end

local CONDITIONS = {
    first_meeting = 'At the first meeting, standing on the first platform',
}

function p.card(frame)
    local name = mw.text.trim(frame.args[1] or '')
    for _, one in ipairs(data.npcs) do
        if one.name == name and one.cardGrant then
            local grant = one.cardGrant
            return frame:preprocess(string.format('{{ItemDisplay|%s}} ×%d<br><small>%s</small>',
                grant.card, grant.quantity, CONDITIONS[grant.condition] or grant.condition))
        end
    end
    return ''
end

-- When the game shows an NPC: from a level, or to some classes; and the level it talks from.
function p.appears(frame)
    local name = mw.text.trim(frame.args[1] or '')
    for _, one in ipairs(data.npcs) do
        if one.name == name and one.appears then
            local shown, lines = one.appears, {}
            if shown.firstCharacterLevel then
                lines[#lines + 1] = "From the first character's class level {{Numdisplay|" .. shown.firstCharacterLevel .. '}}'
            end
            if shown.highestLevel then
                lines[#lines + 1] = 'From a character at class level {{Numdisplay|' .. shown.highestLevel .. '}}'
            end
            if shown.classes then
                local classes = {}
                for _, class in ipairs(shown.classes) do classes[#classes + 1] = '[[' .. class .. ']]' end
                lines[#lines + 1] = 'To a ' .. mw.text.listToText(classes, ', ', ' or ')
            end
            if shown.talkLevel then
                lines[#lines + 1] = 'Talks from class level {{Numdisplay|' .. shown.talkLevel .. '}}'
            end
            return frame:preprocess(table.concat(lines, '<br>'))
        end
    end
    return ''
end

local function byName(name)
    for _, one in ipairs(data.npcs) do
        if one.name == name or one.nameKey == name then return one end
    end
    return nil
end

function p.description(frame)
    local name = mw.text.trim(frame.args[1] or '')
    local one = byName(name)
    if not one then return '' end
    local where = override(name, 'MapLocation') or value(one.location)
    return 'Location: ' .. where .. '&#10;Number of Quests: ' .. value(one.questCount)
end

-- An item in a stored reward or requirement, drawn as a small picture and a
-- link: the hover card ItemDisplay draws is too large for a page of every
-- NPC's quests (the NPC's own page keeps it).
local function light(text)
    return (tostring(text or ''):gsub('{{%s*ItemDisplay%s*|%s*([^|}]+)[^}]*}}', function(item)
        item = mw.text.trim(item)
        return '[[File:' .. item .. '.png|24px|link=' .. item .. ']] [[' .. item .. ']]'
    end))
end

-- One NPC's quests from Module:Quest/data.json, in the game's order, closed.
local function questTable(frame, name)
    local rows = {}
    for _, one in ipairs(mw.loadJsonData('Module:Quest/data.json').quests) do
        if one.npc == name then
            rows[#rows + 1] = { key = tostring(one.order), order = one.order, cells = {
                quest = one.name, task = one.text ~= '' and one.text or '&mdash;',
                needs = light(one.requirements), rewards = light(one.rewards) } }
        end
    end
    table.sort(rows, function(a, b) return a.order < b.order end)
    if #rows == 0 then return '' end
    return T.draw(frame, { name = 'quests-' .. name, caption = name .. "'s Quests", form = 'table',
        class = 'wikitable mw-collapsible mw-collapsed', style = 'width:100%',
        columns = { { id = 'quest', head = 'Quest' }, { id = 'task', head = 'Task' },
            { id = 'needs', head = 'Requirements' }, { id = 'rewards', head = 'Rewards' } },
        rows = rows })
end

function p.questPage(frame)
    local world = mw.text.trim(frame.args.world or '')
    local order = {}
    for _, area in ipairs(T.rows('Area', 'areas')) do
        if order[area.name] == nil then order[area.name] = area.map end
    end
    local maps, byMap = {}, {}
    for _, one in ipairs(data.npcs) do
        if one.world == world and (tonumber(one.questCount) or 0) > 0 then
            -- Several maps are written "A, B": the NPC is listed under the first.
            local map = mw.text.trim(mw.text.split(value(one.location), ',')[1] or '')
            if not byMap[map] then byMap[map] = {}; maps[#maps + 1] = map end
            table.insert(byMap[map], one)
        end
    end
    table.sort(maps, function(a, b) return (order[a] or math.huge) < (order[b] or math.huge) end)
    local out = {}
    for _, map in ipairs(maps) do
        local known = Area.find(map) ~= nil
        out[#out + 1] = '== ' .. (known and frame:expandTemplate { title = 'Area', args = { map } } or map) .. ' =='
        for _, one in ipairs(byMap[map]) do
            local named = known and frame:callParserFunction('#invoke', { 'Area', 'run', Area = map, text = one.name,
                link = one.name }) or ('[[' .. one.name .. ']]')
            out[#out + 1] = '=== ' .. named .. ' ==='
            -- The NPC's picture as its infobox chooses it: <name>.gif, else <name> (NPC).gif.
            for _, file in ipairs({ one.name .. '.gif', one.name .. ' (NPC).gif' }) do
                local title = mw.title.new('File:' .. file)
                if title and title.file and title.file.exists then
                    out[#out + 1] = '[[File:' .. file .. '|link=' .. one.name .. ']]'
                    break
                end
            end
            out[#out + 1] = questTable(frame, one.name)
        end
    end
    return table.concat(out, '\n')
end

return p