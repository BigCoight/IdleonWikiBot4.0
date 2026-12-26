-- Draws the stamps from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Stamps/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This module
-- is safe to edit -- it is presentation.
--
-- p.list  the stamps of one or more categories (type=Combat Stamp, Skills Stamp,
--         Misc Stamp, comma-separated): each stamp, its bonus by level with a
--         level box, and where it comes from. groups=main (the default) draws
--         the stamps something gives out, groups=unobtainable the ones nothing
--         does, as Module:ItemTable splits them

local data = mw.loadJsonData('Module:Stamps/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')
local Sources = require('Module:ItemSources')

local p = {}

-- The stamp's text with its marks filled: `{` is the bonus at the level, `}` one
-- plus it in hundredths, as the game writes them.
local function bonus(one)
    if not one.curve then return T.text(one.text, {}) end
    return T.text(one.text, { ['{'] = PerLevel.text(one.curve), ['}'] = PerLevel.text(one.curve, 'multi') })
end

-- The group Module:ItemTable puts an item in: none where nothing gives it out,
-- event or dungeon where that is all that does, plain otherwise.
local function group(internal, known, seasonal, dungeon)
    if not known[internal] then return 'none' end
    if seasonal[internal] then return 'event' end
    if dungeon[internal] then return 'dungeon' end
    return 'plain'
end

local CALLED = { main = 'plain', unobtainable = 'none' }

function p.list(frame)
    local kinds, stamps = {}, {}
    for kind in mw.text.gsplit(frame.args.type or '', ',', true) do
        kind = mw.text.trim(kind)
        if not data.stamps[kind] then
            return '<span class="error">Module:Stamps: no stamps of type ' .. mw.text.nowiki(kind) .. '</span>'
        end
        kinds[#kinds + 1] = kind
        for _, one in ipairs(data.stamps[kind]) do stamps[#stamps + 1] = one end
    end
    local wanted = CALLED[mw.text.trim(frame.args.groups or 'main')] or 'plain'
    local asking = {}
    for _, one in ipairs(stamps) do asking[#asking + 1] = { internal = one.internal, name = one.name } end
    local said, known, seasonal, dungeon = Sources.bulk(asking)
    local rows = {}
    for _, one in ipairs(stamps) do
        if group(one.internal, known or {}, seasonal or {}, dungeon or {}) == wanted then
            rows[#rows + 1] = { key = one.name, cells = {
                name = '{{ItemDisplay|' .. one.name .. '}}',
                bonus = bonus(one) .. (one.capNote and ('<br>' .. one.capNote) or ''),
                source = said[one.internal] or '',
            } }
        end
    end
    local kind = table.concat(kinds, ', ')
    return T.draw(frame, { name = kind, caption = frame.args.caption or (kind .. 's'), form = 'table',
        class = 'wikitable sortable mw-collapsible', rows = rows, columns = {
            { id = 'name', head = 'Name' }, { id = 'bonus', head = 'Bonus' }, { id = 'source', head = 'Source' } } })
end

return p