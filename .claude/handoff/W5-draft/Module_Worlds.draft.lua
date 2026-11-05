-- Draws what the game places in each area of the Worlds page, from the data
-- IdleonWikiBot publishes.
--
-- The data lives in the tables of Module:Worlds/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- Three sources, each with one job:
--   the data           what the game places: every row, its kind's rule, and a
--                      station's name from its click and its picture from the game
--   Module:Worlds/names.json
--                      the wiki's own name, link and picture for a row where the
--                      game's is not the one the wiki uses, by 'Area/key'; the
--                      wiki's page, which the bot never edits
--   Data:Worlds Notes  information only: a row's `info` (its description),
--                      `anchor` (a jump target) and `hide`, read once per page
--                      through Module:Worlds/Notes
--
-- p.picker    the worlds' banners, each a link to its world's section
-- p.world     World=: a whole world as one collapsible section, its heading kept, every area's
--             heading and table in map order
-- p.area      Area=: one area's heading and table
-- p.problems  the stations names.json does not name, its entries and notes that
--             match no row, and notes that set more than information
--
-- A row follows its kind's rule:
--   enemy    [[File:<Name> Idle.gif]]  [[<Name>]]                     Enemy
--   fishing  [[File:Fishing Spot.gif]] [[Fishing|<Name>]]              Fishing Spot
--   npc      [[File:<Name>.gif]]       [[<Name>]]                     NPC
--   node     the skill's picture       [[<Skill>|<Name> (<Skill>)]]   Source for <item>
--   miniboss [[File:<Name> Idle.gif]]  [[<Name>]]                     Miniboss
--   boss     [[File:<Name> (boss).png]] [[<Name>]]                    World Boss
--   critter  [[File:<Name>.png]]       [[Trapping|<Name> (Trapping)]] Source for <critter>
--   vendor   [[File:<Area> Vendor.gif]] [[Vendors#<Area>|<Area> Vendor]] Vendor
--   totem    [[File:<Totem> Totem.gif]] [[Worship|<Totem>]]           Worship Totem
--   portal   the game's picture        [[#<World section>|<World> Portal]]
--   station  the game's picture        <the game's name for its click>
-- A names.json entry's `name` and `link` replace the rule's name, `img` and
-- `imgLink` its picture (a station's own picture from the game included),
-- `noImg` draws none, `hide` leaves the row out. A station names.json does not
-- name shows a prompt, joins Category:Worlds stations without a wiki name, and
-- is listed by p.problems.

local worship = mw.loadJsonData('Module:Worship/data.json')
local Area = require('Module:Area')

local SUBJECT = 'Worlds'
local T = require('Module:GameTable')
local p = T.subject(SUBJECT, {})

-- Data:Worlds Notes and Data:Worship Notes, parsed once per page.
local NOTES = 'Module:Worlds/Notes'

-- The wiki's own names, links and pictures, by 'Area/key'.
local NAMES = 'Module:' .. SUBJECT .. '/names.json'

-- What a note may set; any other field is listed by p.problems.
local NOTED = { info = true, anchor = true, hide = true }

-- What a station names.json does not name shows in place of its description.
local UNNAMED = '<span class="error">No wiki name for this station yet: add it to [[Module:Worlds/names.json]].</span>[[Category:Worlds stations without a wiki name]]'

-- `name` linked to `page`, or `name` alone where there is no page.
local function linked(page, name)
    return page and ('[[' .. page .. '|' .. name .. ']]') or name
end

-- A node's picture and link by its skill; `%s` is the node's name.
local SKILLS = {
    MINING = { file = '%s Node.png', page = 'Mining', label = '%s Vein (Mining)' },
    CHOPPIN = { file = '%s.png', page = 'Choppin', label = '%s (Choppin)' },
    CATCHING = { file = '%s.png', page = 'Catching', label = '%s (Catching)' },
    FISHING = { file = '%s.png', page = 'Fishing', label = '%s (Fishing)' },
    SPELUNKING = { file = '%s.png', page = 'Spelunking#Cave Nodes', label = '%s (Spelunking)' },
}

-- The data's rows as areas: each `area` row with the rows of its area after it as its
-- `features`, by name; `inOrder` the areas in map order, each with its world's number
-- (the worlds counted in the order the rows reach them).
local byName, inOrder
local function areas()
    if byName then return byName end
    byName, inOrder = {}, {}
    local worlds = {}
    for _, one in ipairs(T.rows(SUBJECT, 'areas')) do
        if one.kind == 'area' then
            if not worlds[one.world] then
                worlds[#worlds + 1] = one.world
                worlds[one.world] = #worlds
            end
            local area = { map = one.map, name = one.name, section = one.section, world = worlds[one.world], features = {} }
            byName[one.name] = area
            inOrder[#inOrder + 1] = area
        elseif byName[one.area] then
            table.insert(byName[one.area].features, one)
        end
    end
    return byName
end

-- Each map's stations (what a player clicks on it), by map.
local byMap
local function stations(map)
    if not byMap then
        byMap = {}
        for _, one in ipairs(T.rows(SUBJECT, 'stations')) do
            byMap[one.map] = byMap[one.map] or {}
            table.insert(byMap[one.map], one)
        end
    end
    return byMap[map] or {}
end

-- The height a portal is drawn at, in px: about half the game's animations (130 to 164).
local PORTAL_HEIGHT = 75

-- An exit's portal picture (the wiki file of the animation the game draws it with), linked to `link`;
-- empty where the wiki holds none.
local byExit
local function portalFile(map, exit, link)
    if not byExit then
        byExit = {}
        for _, one in ipairs(T.rows(SUBJECT, 'portals')) do byExit[one.row] = one.file end
    end
    local file = exit and byExit[tostring(map) .. ':' .. tostring(exit)]
    return file and file ~= '' and ('[[File:' .. file .. '|x' .. PORTAL_HEIGHT .. 'px|link=' .. link .. ']]') or ''
end

-- A table's notes from a parsed notes page, by row: `{ ['Area/Thing'] = args }`.
local function byRow(read, tableName)
    local out = {}
    for _, one in ipairs(read.notes) do
        if one.args[1] == tableName and one.args[2] then out[one.args[2]] = one.args end
    end
    return out
end

local function loaded()
    local read = mw.loadData(NOTES)
    return byRow(read.worlds, 'features'), byRow(read.worship, 'totems'), read.worlds
end

-- Totem n of Module:Worship, named on Data:Worship Notes, by its area.
local function totems(area, worshipNotes)
    local out = {}
    for at, one in ipairs(worship.totems) do
        if one.area == area then
            local named = (worshipNotes[tostring(at)] or {}).totem
            local game = one.name ~= nil and one.name ~= '' and one.name or nil
            out[#out + 1] = { kind = 'totem', name = named or game or ('Totem ' .. at), soul = one.soul,
                file = not named and one.file or nil }
        end
    end
    return out
end

-- A feature's key and its row by its kind's rule; defined below.
local byKind

function byKind(area, one)
    local name = one.name
    if one.kind == 'enemy' then
        return name, { img = '[[File:' .. name .. ' Idle.gif|link=' .. name .. ']]', name = '[[' .. name .. ']]', info = 'Enemy' }
    elseif one.kind == 'fishing' then
        return name, { img = '[[File:Fishing Spot.gif|link=Fishing]]', name = '[[Fishing|' .. name .. ']]', info = 'Fishing Spot' }
    elseif one.kind == 'npc' then
        return name, { img = '[[File:' .. name .. '.gif]]', name = linked(one.page or name, name), info = 'NPC' }
    elseif one.kind == 'node' then
        local skill = SKILLS[one.skill] or { file = '%s.png', page = one.skill, label = '%s' }
        return name, { img = '[[File:' .. string.format(skill.file, name) .. ']]',
            name = '[[' .. skill.page .. '|' .. string.format(skill.label, name) .. ']]',
            info = 'Source for {{ItemDisplay|' .. one.drop .. '}}' }
    elseif one.kind == 'miniboss' then
        return name, { img = '[[File:' .. name .. ' Idle.gif|link=' .. name .. ']]', name = '[[' .. name .. ']]', info = 'Miniboss' }
    elseif one.kind == 'boss' then
        return name, { img = '[[File:' .. name .. ' (boss).png|link=' .. name .. ']]', name = '[[' .. name .. ']]', info = 'World Boss' }
    elseif one.kind == 'critter' then
        return name, { img = '[[File:' .. name .. '.png|link=Trapping]]', name = '[[Trapping|' .. name .. ' (Trapping)]]',
            info = 'Source for {{ItemDisplay|' .. name .. '}}' }
    elseif one.kind == 'portal' then
        local section = one.leadsTo or name
        local map = (areas()[area] or {}).map
        return 'portal ' .. name, { img = portalFile(map, one.exit, '#' .. section),
            name = linked('#' .. section, name .. ' Portal'), info = '',
            shown = name .. ' Portal' }
    elseif one.kind == 'vendor' then
        return 'vendor', { img = '[[File:' .. area .. ' Vendor.gif]]',
            name = '[[Vendors#' .. area .. '|' .. area .. ' Vendor]]', info = 'Vendor', shown = area .. ' Vendor' }
    elseif one.kind == 'totem' then
        return name, { img = '[[File:' .. (one.file or (name .. ' Totem.gif')) .. ']]', name = '[[Worship|' .. name .. ']]',
            info = '[[Worship]] Totem (Tower Defence)<br>Source for {{ItemDisplay|' .. one.soul .. '}}' }
    elseif one.kind == 'sprite' then
        return one.sprite, { img = one.file and ('[[File:' .. one.file .. ']]') or '', name = name, info = '' }
    end
    return one.sprite, nil
end

-- An area's table: the row's picture and name in its title cell, and what it is.
local COLUMNS = {
    { id = 'name', head = 'Name' },
    { id = 'info', head = 'Info' },
}

-- A row as GameTable draws it: the picture before the name, the anchor (a jump target)
-- around the name.
local function row(key, cells)
    local name = cells.anchor and ('<span id="' .. cells.anchor .. '">' .. cells.name .. '</span>') or cells.name
    local img = cells.img or ''
    return { key = key, cells = { name = (img ~= '' and (img .. ' ') or '') .. name, info = cells.info or '' } }
end

-- One area's features in the data's order, then its stations (an NPC's station is
-- that NPC's row), then its totems.
local function features(area, worshipNotes)
    local one = areas()[area]
    local out = {}
    -- A station whose sprite is the picture an NPC row of the area draws (<Name>.gif) is
    -- that NPC, though the game names its actor otherwise (Jelly's is JellyCube).
    local seen, drawn = {}, {}
    for _, feature in ipairs(one and one.features or {}) do
        out[#out + 1] = feature
        if feature.kind == 'npc' then drawn[feature.name .. '.gif'] = true end
    end
    for _, station in ipairs(one and stations(one.map) or {}) do
        if not station.npc and not seen[station.picture] and not (station.file and drawn[station.file]) then
            seen[station.picture] = true
            out[#out + 1] = { kind = 'sprite', sprite = station.picture, name = station.name, file = station.file }
        end
    end
    for _, totem in ipairs(totems(area, worshipNotes)) do out[#out + 1] = totem end
    return out
end

-- The row with the wiki's own name, link and picture from names.json.
local function named(feature, cells, wiki)
    if wiki.name or wiki.link then
        cells.name = linked(wiki.link, wiki.name or cells.shown or feature.name)
    end
    if wiki.noImg then
        cells.img = ''
    elseif wiki.img then
        cells.img = '[[File:' .. wiki.img .. (wiki.imgLink and ('|link=' .. wiki.imgLink) or '') .. ']]'
    end
    if feature.kind == 'sprite' and not wiki.name then cells.info = UNNAMED end
    return cells
end

-- One area's rows.
local function rows(area, notes, worshipNotes)
    local names = mw.loadJsonData(NAMES)
    local out = {}
    for _, feature in ipairs(features(area, worshipNotes)) do
        local key, cells = byKind(area, feature)
        local wiki = names[area .. '/' .. key] or {}
        local note = notes[area .. '/' .. key] or {}
        if cells and not wiki.hide and (note.hide == nil or note.hide == '') then
            cells = named(feature, cells, wiki)
            for _, field in ipairs({ 'info', 'anchor' }) do
                if note[field] and note[field] ~= '' then cells[field] = note[field] end
            end
            out[#out + 1] = row(key, cells)
        end
    end
    return out
end

-- The characters each area's entrance waits for: a locked map's first exit
-- (Module:PortalRequirements' `characters`) leads to its `characters_to`, or to
-- its one exit. An exit back to the map itself leads nowhere and is no lock.
local locked
local function locks()
    if locked then return locked end
    locked = {}
    for _, one in ipairs(T.rows('PortalRequirements', 'world')) do
        local count = tonumber(one.characters)
        local leads = {}
        for _, lead in ipairs(one.leads or {}) do leads[#leads + 1] = lead end
        local to = one.characters_to or (#leads == 1 and leads[1]) or nil
        if count and count > 1 and to and to ~= one.area then locked[to] = count end
    end
    return locked
end

-- The wiki's own rows (names.json `rows`: `img`, `name`, `info` as wikitext), keyed by name.
local function wikiRows(list)
    local out = {}
    for _, one in ipairs(list or {}) do out[#out + 1] = row(one.name, one) end
    return out
end

-- An area's heading (Module:AreaMapDisplay) and its table through Module:GameTable.
local function heading(frame, area)
    return frame:preprocess('{{#invoke:AreaMapDisplay|section|Area=' .. area .. '}}')
end

local function section(frame, area, list)
    return heading(frame, area) .. '\n' .. T.draw(frame, { name = 'area', class = 'wikitable gt-subject gt-worlds gt-worlds-areas',
        title = 'name', columns = COLUMNS, rows = list })
end

-- An area's heading row: thin, its heading drawn without the spacing Module:AreaMapDisplay
-- gives it on its own, and set apart from the rows above by a band of the section's colour.
local AREA_HEAD = '! colspan="%d" class="gt-worlds-area" style="padding:4px 8px;border-top:8px solid var(--base-2)" | %s'

-- An area's rows under its heading, as a heading row of its world's table.
local function under(frame, area, list, out)
    local drawn = heading(frame, area):gsub('margin:2em 0 %-1em', 'margin:0')
    out[#out + 1] = { raw = string.format(AREA_HEAD, #COLUMNS, drawn) }
    for _, one in ipairs(list) do out[#out + 1] = one end
end

-- One area's rows: the game's, the wiki's own extra rows (names.json `<Area>.rows`), then the
-- line on the characters its entrance waits for.
local function areaRows(area, notes, worshipNotes, names)
    local out = rows(area, notes, worshipNotes)
    for _, extra in ipairs(wikiRows((names[area] or {}).rows)) do out[#out + 1] = extra end
    local count = locks()[area]
    if count then
        out[#out + 1] = { raw = "|colspan='3'|Portal Requirement must be met on the previous map with {{Numdisplay|" ..
            count .. "}} characters to enter this map" }
    end
    return out
end

function p.area(frame)
    local asked = mw.text.trim(frame.args.Area or '')
    local found = Area.find(asked)
    local area = found and found.name or asked
    local notes, worshipNotes = loaded()
    return section(frame, area, areaRows(area, notes, worshipNotes, mw.loadJsonData(NAMES)))
end

-- The worlds in order, each { number, section, header } (names.json `World <n>.header`, the
-- wiki's banner code: <header> header.png).
local function worlds()
    areas()
    local names = mw.loadJsonData(NAMES)
    local out = {}
    for _, one in ipairs(inOrder) do
        if not out[one.world] then
            out[one.world] = { number = one.world, section = one.section, header = (names['World ' .. one.world] or {}).header }
        end
    end
    return out
end

local function worldId(number)
    return 'world-' .. number
end

function p.picker(frame)
    local groups = {}
    for _, one in ipairs(worlds()) do
        groups[#groups + 1] = { id = worldId(one.number), name = one.section,
            image = one.header and (one.header .. ' header.png') or nil }
    end
    return frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) .. T.picker({ groups = groups, banners = true })
end

-- A whole world: one collapsible section under its heading, its map, then one table of every area
-- the game places in it in the game's map order, each under its heading row and followed by the
-- wiki's own sections names.json places after it (`World <n>.sections`: `after`, `area`, `rows` as
-- an area's `rows` are). One table, so the section's head holds one Table/Cards switch.
function p.world(frame)
    local number = tonumber(frame.args.World)
    local world = worlds()[number or 0]
    if not world then return '<span class="error">Worlds: no world ' .. tostring(frame.args.World) .. '</span>' end
    local names = mw.loadJsonData(NAMES)
    local wiki = names['World ' .. number] or {}
    local notes, worshipNotes = loaded()
    local out = {
        frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }),
        T.sectionStart({ id = worldId(number), name = world.section, heading = 2 }),
        frame:preprocess('{{#invoke:AreaMapDisplay|map|World=' .. number .. '}}'),
    }
    local rows = {}
    for _, one in ipairs(inOrder) do
        if one.world == number then
            under(frame, one.name, areaRows(one.name, notes, worshipNotes, names), rows)
            for _, extra in ipairs(wiki.sections or {}) do
                if extra.after == one.name then under(frame, extra.area, wikiRows(extra.rows), rows) end
            end
        end
    end
    out[#out + 1] = T.draw(frame, { name = 'world', class = 'wikitable gt-subject gt-worlds gt-worlds-areas',
        title = 'name', columns = COLUMNS, rows = rows })
    out[#out + 1] = T.sectionEnd()
    return table.concat(out, '\n')
end

-- The stations names.json does not name, its entries and the notes that match no
-- row, and the lines the notes page could not read, once per page.
function p.problems(frame)
    local notes, worshipNotes, read = loaded()
    local names = mw.loadJsonData(NAMES)
    local known = {}
    local out = {}
    areas()
    for _, one in ipairs(inOrder) do
        for _, feature in ipairs(features(one.name, worshipNotes)) do
            local key = one.name .. '/' .. (byKind(one.name, feature))
            known[key] = true
            local wiki = names[key] or {}
            if feature.kind == 'sprite' and not wiki.name and not wiki.hide then
                out[#out + 1] = '<span class="error">Worlds: names.json does not name the station ' .. key .. '</span>'
            end
        end
    end
    for key in pairs(names) do
        if key ~= '_about' and not known[key] and not areas()[key] and not key:match('^World %d+$') then
            out[#out + 1] = '<span class="error">Module:Worlds/names.json: ' .. key .. ' matches no row</span>'
        end
    end
    for _, line in ipairs(read.problems) do out[#out + 1] = '<span class="error">Data:Worlds Notes, ' .. line .. '</span>' end
    for key in pairs(notes) do
        if not known[key] then
            out[#out + 1] = '<span class="error">Data:Worlds Notes: TableNote features|' .. key .. ' matches no row</span>'
        end
        for field in pairs(notes[key]) do
            if type(field) == 'string' and not NOTED[field] then
                out[#out + 1] = '<span class="error">Data:Worlds Notes: TableNote features|' .. key .. ' sets ' ..
                    field .. ', which is not information (names belong on Module:Worlds/names.json)</span>'
            end
        end
    end
    table.sort(out)
    return table.concat(out, '<br>')
end

return p
