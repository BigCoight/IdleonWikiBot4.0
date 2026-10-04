-- Draws what the game places in each area of the Worlds page, from the data
-- IdleonWikiBot publishes.
--
-- The data lives at Module:Worlds/data.json and is written by the bot from the
-- game's own lists: each area's enemy, NPCs, skilling nodes, vendor and the
-- sprites its map places. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own words for a
-- row (a picture, a link, a description the rule below does not give) live on
-- Data:Worlds Notes (see Template:TableNote).
--
-- p.area      Area=: one area's rows, inside the table {{AreaSection}} opens
-- p.problems  the notes on Data:Worlds Notes that match no row, once per page
--
-- A row follows its kind's rule:
--   enemy   [[File:<Name> Idle.gif]]  [[<Name>]]                     Enemy
--   npc     [[File:<Name>.gif]]       [[<Name>]]                     NPC
--   node    the skill's picture       [[<Skill>|<Name> (<Skill>)]]   Source for <item>
--   miniboss [[File:<Name> Idle.gif]] [[<Name>]]                     Miniboss
--   boss    [[File:<Name> (boss).png]] [[<Name>]]                   World Boss
--   critter [[File:<Name>.png]]       [[Trapping|<Name> (Trapping)]] Source for <critter>
--   vendor  [[File:<Area> Vendor.gif]] [[Vendors#<Area>|<Area> Vendor]] Vendor
--   totem   [[File:<Totem> Totem.gif]] [[Worship|<Totem>]]           Worship Totem
-- A sprite (a station, an entrance) and a portal into another world have no
-- name in the game: each is drawn only where a note names it. A note's `img`
-- of `-` draws the row with no picture (the wiki has none yet). A note's `img`, `name`, `info` and `anchor` replace
-- the rule's; `hide` leaves a row out.

local data = mw.loadJsonData('Module:Worlds/data.json')
local worship = mw.loadJsonData('Module:Worship/data.json')
local Area = require('Module:Area')
local T = require('Module:GameTable')

local p = {}

local NOTES = 'Data:Worlds Notes'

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
    for _, one in ipairs(data.areas) do byName[one.name] = one end
    return byName
end

-- Totem n of Module:Worship, named on Data:Worship Notes, by its area.
local function totems(area, worshipNotes)
    local out = {}
    for at, one in ipairs(worship.totems) do
        if one.area == area then
            local named = (worshipNotes.get('totems', at) or {}).totem
            out[#out + 1] = { kind = 'totem', name = named or ('Totem ' .. at), soul = one.soul }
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
    elseif one.kind == 'totem' then
        return name, { img = '[[File:' .. name .. ' Totem.gif]]', name = '[[Worship|' .. name .. ']]',
            info = '[[Worship]] Totem (Tower Defence)<br>Source for {{ItemDisplay|' .. one.soul .. '}}' }
    end
    return one.sprite, nil
end

local function row(cells)
    local name = cells.anchor and ('<span id="' .. cells.anchor .. '">' .. cells.name .. '</span>') or cells.name
    return '|-\n|' .. cells.img .. '\n|' .. name .. '\n|' .. (cells.info or '')
end

-- One area's rows: its features in the data's order, then its totems.
local function rows(area, notes, worshipNotes)
    local one = areas()[area]
    local features = {}
    for _, feature in ipairs(one and one.features or {}) do features[#features + 1] = feature end
    for _, totem in ipairs(totems(area, worshipNotes)) do features[#features + 1] = totem end
    local out = {}
    for _, feature in ipairs(features) do
        local key, cells = byRule(area, feature)
        local note = notes.get('features', area .. '/' .. key) or {}
        if note.hide == nil or note.hide == '' then
            cells = cells or {}
            for _, field in ipairs({ 'img', 'name', 'info', 'anchor' }) do
                if note[field] and note[field] ~= '' then cells[field] = note[field] end
            end
            -- A sprite or a portal is a row only where a note names it.
            if cells.img == '-' then cells.img = '' end
            if cells.name and cells.img then out[#out + 1] = row(cells) end
        end
    end
    return out
end

function p.area(frame)
    local asked = mw.text.trim(frame.args.Area or '')
    local found = Area.find(asked)
    local area = found and found.name or asked
    local out = rows(area, T.notes(NOTES), T.notes('Data:Worship Notes'))
    return frame:preprocess(table.concat(out, '\n'))
end

function p.problems(frame)
    local notes, worshipNotes = T.notes(NOTES), T.notes('Data:Worship Notes')
    for _, one in ipairs(data.areas) do rows(one.name, notes, worshipNotes) end
    return table.concat(notes.problems('features'), '<br>')
end

return p
