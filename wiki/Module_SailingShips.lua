-- Draws Sailing's tables from the data IdleonWikiBot publishes: the ship
-- upgrade tables, the islands, the artifacts and the captain bonuses.
--
-- The data lives at Module:SailingShips/data.json and is written by the bot
-- from the game's own rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.table  one upgrade kind's table: upgrade=loot or upgrade=speed, and an
--          optional caption. A row per upgrade, a column per ship slot, and
--          the value the upgrade gives. One call draws the whole table, which
--          keeps the page far under the include limit.
-- p.islands    every island, its treasures and the artifacts it can turn up
-- p.artifacts  every artifact under its island, with each form's bonus
-- p.captains   each captain bonus, its least roll and its most per tier
-- p.slots      each captain and ship slot's cost
-- p.frames     the ship level each frame is drawn from
-- p.chests     each chest tier's base chance

local data = mw.loadJsonData('Module:SailingShips/data.json')
local Numbers = require('Module:NumberFormater')
local p = {}

-- Every amount is drawn as {{Numdisplay}} draws it: the game's own notation,
-- the exact figure on hover. '%.0f' writes the whole number out in full, which
-- NumberFormater needs: it refuses exponent notation.
local function amount(value)
    if value == nil then return '&mdash;' end
    return Numbers.formatnumberwithtootip(string.format('%.0f', value))
end

local function treasure(kind)
    return '[[File:Sailing Treasure ' .. tostring(kind) .. '.png|36px|link=]]'
end

function p.table(frame)
    local kind = frame.args.upgrade
    local table_ = kind and data[kind]
    if not table_ then
        return '<span class="error">SailingShips needs upgrade=loot or upgrade=speed</span>'
    end
    local out = { '{| class="wikitable alterrows mw-collapsible mw-collapsed"' }
    local caption = frame.args.caption
    if caption and caption ~= '' then out[#out + 1] = '|+ ' .. caption end

    local ships, icons = {}, {}
    for slot, paid_in in ipairs(table_.costTypes) do
        ships[#ships + 1] = tostring(slot)
        icons[#icons + 1] = treasure(paid_in)
    end
    out[#out + 1] = '! Ship !!' .. table.concat(ships, '!!') ..
        '!!rowspan=2|Resulting<br/>Value'
    out[#out + 1] = '|-'
    out[#out + 1] = '!Upg#'
    out[#out + 1] = '!' .. table.concat(icons, '!!')

    for _, row in ipairs(table_.rows) do
        local cells = {}
        if row.costs then
            for _, cost in ipairs(row.costs) do cells[#cells + 1] = amount(cost) end
        else
            for _ = 1, #ships do cells[#cells + 1] = '&mdash;' end
        end
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. tostring(row.upgrade)
        out[#out + 1] = '|' .. table.concat(cells, '||')
        out[#out + 1] = '|' .. amount(row.value)
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

-- The wiki's own facts on the islands, artifacts and captains tables live on
-- Data:Sailing Notes, one SailingNote call per note, read through Module:Notes:
--   SailingNote|Islands|<island>     display= replaces the island's name cell
--   SailingNote|Artifacts|<artifact> display= replaces the main bonus; note= follows it
--   SailingNote|Captains|<n>         display= replaces bonus n's effect cell
--   SailingNote|Captains|after       display= is a row under the table
local Notes = require('Module:Notes')
local NOTES_PAGE = 'Data:Sailing Notes'
local NOTE_TEMPLATE = 'SailingNote'

-- Where an artifact's icon is filed under another name than its own.
local ARTIFACT_ICON = { ['Genie Lamp'] = 'Genie Lamp (Sailing)' }

local FORM_HEADS = { 'Ancient', 'Eldritch', 'Sovereign', 'Omnipotent', 'Transcendent' }

local notes_cache
local function notes()
    if notes_cache then return notes_cache end
    local read = Notes.read(NOTES_PAGE, NOTE_TEMPLATE)
    local by = {}
    for _, one in ipairs(read.notes) do
        local list = (one.args[1] or ''):lower()
        by[list] = by[list] or {}
        by[list][one.args[2] or ''] = one.args
    end
    notes_cache = { by = by, problems = read.problems }
    return notes_cache
end

local function note_for(list, key)
    local by = notes().by[list]
    return by and by[tostring(key)] or nil
end

-- Under a table: the notes page's unreadable calls, and every note on the
-- table's list whose key matches nothing drawn.
local function problems_after(out, list, keys)
    for _, problem in ipairs(notes().problems) do
        out[#out + 1] = '<span class="error">' .. NOTES_PAGE .. ', ' .. problem .. '</span>'
    end
    local stray = {}
    for key, _ in pairs(notes().by[list] or {}) do
        if not keys[key] then stray[#stray + 1] = key end
    end
    table.sort(stray)
    for _, key in ipairs(stray) do
        out[#out + 1] = '<span class="error">' .. NOTES_PAGE .. ': ' .. NOTE_TEMPLATE .. ' ' ..
            list .. ' ' .. mw.text.nowiki(key) .. ' matches nothing drawn</span>'
    end
end

local function icon(name, text)
    return '{{Icons|' .. name .. (text and ('|text=' .. text) or '') .. '}}'
end

local function artifact_icon(name)
    return icon(ARTIFACT_ICON[name] or name, name)
end

-- The game's text as drawn: `{` is the artifact's amount, a value the game
-- fills from a save (`}` or `$`) is X, and `@` is a line break.
-- The game's text, its running total ("Total Bonus: +}% coins") left out: the
-- wiki has no save to fill it from.
local function game_text(text, amount)
    text = text:gsub('%s*Total[ _]Bonus:[^@]*', '')
    text = text:gsub('{', amount and tostring(amount) or 'X'):gsub('[}$]', 'X')
    text = text:gsub('%s*@%s*', '<br>'):gsub('<br>(<br>)+', '<br>')
    text = text:gsub('^<br>', ''):gsub('<br>$', '')
    return text
end

-- Every island: its treasures, route distance, cloud unlock, captain EXP and
-- the artifacts it can turn up.
function p.islands(frame)
    local out = { '{| class="wikitable mw-collapsible"' }
    local caption = frame.args.caption
    if caption and caption ~= '' then out[#out + 1] = '|+ ' .. caption end
    out[#out + 1] = '!#!!Name!!Normal<br/>Treasure!!Rare<br/>Treasure!!Route Distance<br/>Value' ..
        '!!Cloud Unlock<br/>Value!!Captain EXP<br/>Gained!!Possible Relics'
    local keys = {}
    for _, island in ipairs(data.islands) do
        keys[island.name] = true
        local note = note_for('islands', island.name)
        local name = (note and note.display and note.display ~= '') and note.display or island.name
        local relics = {}
        for _, artifact in ipairs(island.artifacts) do relics[#relics + 1] = artifact_icon(artifact) end
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. (island.index + 1) .. '||' .. name ..
            '||' .. icon('Sailing Treasure ' .. island.treasures[1]) ..
            '||' .. icon('Sailing Treasure ' .. island.treasures[2]) ..
            '||' .. amount(island.distance) .. '||' .. amount(island.cloudUnlock) ..
            '||' .. amount(island.captainExp) .. '||' .. table.concat(relics, ', ')
    end
    out[#out + 1] = '|}'
    problems_after(out, 'islands', keys)
    return frame:preprocess(table.concat(out, '\n'))
end

-- Every artifact under its island: the main bonus, and each form's.
function p.artifacts(frame)
    local by_name = {}
    for _, artifact in ipairs(data.artifacts) do by_name[artifact.name] = artifact end
    local out = { '{| class="wikitable"' }
    local caption = frame.args.caption
    if caption and caption ~= '' then out[#out + 1] = '|+ ' .. caption end
    out[#out + 1] = '! style="width:25%;" | Name & Main Effect'
    out[#out + 1] = '! style="width:15%;" | ' .. table.concat(FORM_HEADS, '!!')
    local keys = {}
    for _, island in ipairs(data.islands) do
        out[#out + 1] = '|-'
        out[#out + 1] = '!colspan="6" style="text-align:center"|[[File:Sailing Treasure ' ..
            island.treasures[1] .. '.png|30px|link=]] ' .. island.name .. ' (#' .. (island.index + 1) .. ')'
        for _, name in ipairs(island.artifacts) do
            local artifact = by_name[name]
            keys[name] = true
            local note = note_for('artifacts', name)
            local main = (note and note.display and note.display ~= '') and note.display
                or game_text(artifact.bonus, artifact.bonusQty)
            if note and note.note and note.note ~= '' then main = main .. ' ' .. note.note end
            out[#out + 1] = '|-'
            out[#out + 1] = '|' .. artifact_icon(name)
            for _, form in ipairs(artifact.forms) do
                out[#out + 1] = '|rowspan="2"|' .. (form ~= '' and game_text(form) or '&mdash;')
            end
            out[#out + 1] = '|-'
            out[#out + 1] = '| ' .. main
        end
    end
    out[#out + 1] = '|}'
    problems_after(out, 'artifacts', keys)
    return frame:preprocess(table.concat(out, '\n'))
end

-- Each captain bonus: the least it rolls and the most at each tier. The game
-- keeps a roll as floor(0.15 * roll); tier 6 has a higher floor of its own.
function p.captains(frame)
    -- Counted with ipairs: `#` on mw.loadJsonData's read-only proxy is 0.
    local tiers = 0
    for _ in ipairs(data.captains[1].most) do tiers = tiers + 1 end
    local out = { '{| class="wikitable"' }
    local caption = frame.args.caption
    if caption and caption ~= '' then out[#out + 1] = '|+ ' .. caption end
    local heads = {}
    for tier = 0, tiers - 1 do heads[#heads + 1] = tostring(tier) end
    out[#out + 1] = '! rowspan=2| Icon !! rowspan=2| Effect !! rowspan=2| Min'
    out[#out + 1] = '! colspan=' .. tiers .. '| Max Effect*'
    out[#out + 1] = '|-'
    out[#out + 1] = '!' .. table.concat(heads, '!!')
    local keys = { after = true }
    for _, captain in ipairs(data.captains) do
        keys[tostring(captain.index)] = true
        local note = note_for('captains', captain.index)
        local effect = (note and note.display and note.display ~= '') and note.display
            or (captain.bonus:gsub('^%+?{', ''))
        local most = {}
        for _, value in ipairs(captain.most) do most[#most + 1] = amount(value) end
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. icon('Captain Effect ' .. captain.index) .. '||' .. effect ..
            '||' .. amount(captain.least) .. '||' .. table.concat(most, '||')
    end
    local after = note_for('captains', 'after')
    if after and after.display and after.display ~= '' then
        out[#out + 1] = '|-'
        out[#out + 1] = "|colspan='100%'|" .. after.display
    end
    out[#out + 1] = '|}'
    problems_after(out, 'captains', keys)
    return frame:preprocess(table.concat(out, '\n'))
end

local T = require('Module:GameTable')

function p.slots(frame)
    local columns, captain, ship = { { id = 'what', head = 'Slot:' } }, { what = 'Captain Slots' }, { what = 'Ship Slots' }
    for _, one in ipairs(data.slots) do
        local id = 's' .. string.format('%d', one.slot)
        columns[#columns + 1] = { id = id, head = string.format('%d', one.slot) }
        captain[id], ship[id] = T.amount(one.captain), T.amount(one.ship)
    end
    return T.draw(frame, { name = 'slots', form = 'table', columns = columns,
        rows = { { key = 'captain', cells = captain }, { key = 'ship', cells = ship } } })
end

function p.frames(frame)
    local columns, images = { { id = 'what', head = 'Level' } }, { what = 'Image' }
    for _, one in ipairs(data.frames) do
        local id = 'f' .. string.format('%d', one.frame)
        columns[#columns + 1] = { id = id, head = string.format('%d', math.max(1, one.from)) ..
            (one.gridSquare and ' (with its grid square)' or '') }
        images[id] = '{{Icons|Sailing Ship Tier ' .. string.format('%d', one.frame + 1) .. '}}'
    end
    return T.draw(frame, { name = 'frames', form = 'table', columns = columns, rows = { { key = 'image', cells = images } } })
end

function p.chests(frame)
    local rows = {}
    for _, one in ipairs(data.chests) do
        local tier = string.format('%d', one.tier)
        rows[#rows + 1] = { key = one.tier, cells = {
            chest = '[[File:Sail Chest ' .. tier .. '.png|link=]]', name = '[[File:Sail Chest ' .. tier .. ' - Name.png|link=]]',
            chance = T.chance(one.chance),
        } }
    end
    return T.draw(frame, { name = 'chests', form = 'table', rows = rows, columns = {
        { id = 'chest', head = '' }, { id = 'name', head = 'Name' }, { id = 'chance', head = 'Base Chance' } } })
end

return p