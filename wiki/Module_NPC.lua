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
-- p.plain   the same value with no link or mark, for #seo.

local data = mw.loadJsonData('Module:NPC/data.json')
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
            links[#links + 1] = frame:expandTemplate { title = 'Area', args = { one } }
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

return p
