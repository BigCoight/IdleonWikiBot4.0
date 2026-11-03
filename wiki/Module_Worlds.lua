-- Draws what the game places in each area of the Worlds page, from the data
-- IdleonWikiBot publishes.
--
-- The data lives in the tables of Module:Worlds/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
-- The wiki's own words for a row (a picture, a link, a description the rule below
-- does not give) live on Data:Worlds Notes (see Template:TableNote), read once per
-- page through Module:Worlds/Notes: the page calls this once per area, and a notes
-- page read on every call runs past the time scripts are allowed.
--
-- p.area      Area=: one area's rows, inside the table {{AreaSection}} opens
-- p.problems  the notes on Data:Worlds Notes that match no row, and the stations no note
--             names, once per page
--
-- A row follows its kind's rule:
--   enemy    [[File:<Name> Idle.gif]]  [[<Name>]]                     Enemy
--   npc      [[File:<Name>.gif]]       [[<Name>]]                     NPC
--   node     the skill's picture       [[<Skill>|<Name> (<Skill>)]]   Source for <item>
--   miniboss [[File:<Name> Idle.gif]]  [[<Name>]]                     Miniboss
--   boss     [[File:<Name> (boss).png]] [[<Name>]]                    World Boss
--   critter  [[File:<Name>.png]]       [[Trapping|<Name> (Trapping)]] Source for <critter>
--   vendor   [[File:<Area> Vendor.gif]] [[Vendors#<Area>|<Area> Vendor]] Vendor
--   totem    [[File:<Totem> Totem.gif]] [[Worship|<Totem>]]           Worship Totem
--   sprite   the data's picture        the data's name                a prompt to add a note
-- A sprite (a station, an entrance) is drawn from the data whether or not a note
-- names it; one no note names shows a prompt to add one, joins
-- Category:Worlds stations without a note, and is listed by p.problems. A portal
-- into another world has no name in the game: it is drawn only where a note names
-- it. A note's `img`, `name`, `info` and `anchor` replace the rule's; an `img` of
-- `-` draws the row with no picture (the wiki has none yet); `hide` leaves a row out.

local worship = mw.loadJsonData('Module:Worship/data.json')
local Area = require('Module:Area')

local T = require('Module:GameTable')
local p = T.subject('Worlds', {})

-- Data:Worlds Notes and Data:Worship Notes, parsed once per page.
local NOTES = 'Module:Worlds/Notes'

-- What a station no note names shows in place of its description, by its note's key.
local function prompt(key)
    return '<span class="error">No note names this station: add <code>' ..
        mw.text.nowiki('{{TableNote|features|' .. key .. '|name=…|info=…}}') ..
        '</code> to [[Data:Worlds Notes]].</span>[[Category:Worlds stations without a note]]'
end

-- A node's picture and link by its skill; `%s` is the node's name.
local SKILLS = {
    MINING = { file = '%s Node.png', page = 'Mining', label = '%s Vein (Mining)' },
    CHOPPIN = { file = '%s.png', page = 'Choppin', label = '%s (Choppin)' },
    CATCHING = { file = '%s.png', page = 'Catching', label = '%s (Catching)' },
    FISHING = { file = '%s.png', page = 'Fishing', label = '%s (Fishing)' },
    SPELUNKING = { file = '%s.png', page = 'Spelunking#Cave Nodes', label = '%s (Spelunking)' },
}

local byName
local function areas()
    if byName then return byName end
    byName = {}
    for _, one in ipairs(T.rows('Worlds', 'areas')) do byName[one.name] = one end
    return byName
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

-- A feature's key on Data:Worlds Notes, and its row by the rule.
local function byRule(area, one)
    local name = one.name
    if one.kind == 'enemy' then
        return name, { img = '[[File:' .. name .. ' Idle.gif|link=' .. name .. ']]', name = '[[' .. name .. ']]', info = 'Enemy' }
    elseif one.kind == 'npc' then
        return name, { img = '[[File:' .. name .. '.gif]]', name = '[[' .. name .. ']]', info = 'NPC' }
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
        -- A portal's picture is not one of the game's names: a note draws it.
        return 'portal ' .. name, nil
    elseif one.kind == 'vendor' then
        return 'vendor', { img = '[[File:' .. area .. ' Vendor.gif]]',
            name = '[[Vendors#' .. area .. '|' .. area .. ' Vendor]]', info = 'Vendor' }
    elseif one.kind == 'sprite' then
        return one.sprite, { img = '', name = one.name or one.sprite,
            info = prompt(area .. '/' .. one.sprite), unnamed = true }
    elseif one.kind == 'totem' then
        return name, { img = '[[File:' .. (one.file or (name .. ' Totem.gif')) .. ']]', name = '[[Worship|' .. name .. ']]',
            info = '[[Worship]] Totem (Tower Defence)<br>Source for {{ItemDisplay|' .. one.soul .. '}}' }
    end
    return one.sprite, nil
end

local function row(cells)
    local name = cells.anchor and ('<span id="' .. cells.anchor .. '">' .. cells.name .. '</span>') or cells.name
    return '|-\n|' .. cells.img .. '\n|' .. name .. '\n|' .. (cells.info or '')
end

-- One area's features in the data's order, then its totems.
local function features(area, worshipNotes)
    local one = areas()[area]
    local out = {}
    for _, feature in ipairs(one and one.features or {}) do out[#out + 1] = feature end
    for _, totem in ipairs(totems(area, worshipNotes)) do out[#out + 1] = totem end
    return out
end

-- One area's rows.
local function rows(area, notes, worshipNotes)
    local out = {}
    for _, feature in ipairs(features(area, worshipNotes)) do
        local key, cells = byRule(area, feature)
        -- The wiki's picture where the rule names another file or none (the data's file, link, noPicture).
        if feature.file or feature.noPicture then
            cells = cells or {}
            cells.img = feature.noPicture and '' or
                ('[[File:' .. feature.file .. (feature.link and ('|link=' .. feature.link) or '') .. ']]')
        end
        local note = notes[area .. '/' .. key] or {}
        if note.hide == nil or note.hide == '' then
            cells = cells or {}
            for _, field in ipairs({ 'img', 'name', 'info', 'anchor' }) do
                if note[field] and note[field] ~= '' then cells[field] = note[field] end
            end
            -- A station a note names shows the note's description, or none.
            if next(note) ~= nil and cells.unnamed then
                cells.info = (note.info and note.info ~= '') and note.info or ''
            end
            -- A portal is a row only where a note names it.
            if cells.img == '-' then cells.img = '' end
            if cells.name and cells.img then out[#out + 1] = row(cells) end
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

function p.area(frame)
    local asked = mw.text.trim(frame.args.Area or '')
    local found = Area.find(asked)
    local area = found and found.name or asked
    local notes, worshipNotes = loaded()
    local out = rows(area, notes, worshipNotes)
    local count = locks()[area]
    if count then
        out[#out + 1] = "|-\n|colspan='3'|Portal Requirement must be met on the previous map with {{Numdisplay|" ..
            count .. "}} characters to enter this map"
    end
    return frame:preprocess(table.concat(out, '\n'))
end

-- The notes that match no row of any area, and the lines the notes page could
-- not read, once per page.
function p.problems(frame)
    local notes, worshipNotes, read = loaded()
    local known = {}
    local out = {}
    for _, one in ipairs(T.rows('Worlds', 'areas')) do
        for _, feature in ipairs(features(one.name, worshipNotes)) do
            local key = one.name .. '/' .. (byRule(one.name, feature))
            known[key] = true
            if feature.kind == 'sprite' and not notes[key] then
                out[#out + 1] = '<span class="error">Data:Worlds Notes: no note names the station ' .. key .. '</span>'
            end
        end
    end
    for _, line in ipairs(read.problems) do out[#out + 1] = '<span class="error">Data:Worlds Notes, ' .. line .. '</span>' end
    for key in pairs(notes) do
        if not known[key] then
            out[#out + 1] = '<span class="error">Data:Worlds Notes: TableNote features|' .. key .. ' matches no row</span>'
        end
    end
    table.sort(out)
    return table.concat(out, '<br>')
end

return p