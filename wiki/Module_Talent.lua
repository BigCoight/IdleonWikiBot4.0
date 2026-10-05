-- Stores the Talents Cargo table from Module:Talent/data.json.
--
-- The data page is written by IdleonWikiBot from the game's files and must not
-- be edited. This module is presentation and glue, and is safe to edit.
--
--   p.store    one TalentStore per talent. Called by Data:Talents.
--   p.talents  how many talents the data holds.
--   p.note     a talent's note, cap or source. Called by Template:TalentTable/row.
--   p.tab      one talent tab as GameTable cards. Called by Template:TalentTable.
--
-- Tab membership is Module:TalentTab and Data:Talent tabs.

local data = mw.loadJsonData('Module:Talent/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    if one == true then return '1' end
    if one == false then return '0' end
    return tostring(one)
end

-- The game marks a talent's two value slots with `{` and `}`; Template:Talent
-- and the script behind it expect `(Table 1)` and `(Table 2)`. Translated here
-- rather than in the data, which holds what the game holds.
local function slots(text)
    if text == nil then return '' end
    local out = tostring(text):gsub('{', '(Table 1)'):gsub('}', '(Table 2)')
    return out
end

function p.store(frame)
    local out = {}
    for _, t in ipairs(data.talents) do
        out[#out + 1] = table.concat({
            '{{TalentStore',
            '|id=', value(t.id),
            '|name=', value(t.name),
            '|nameKey=', value(t.nameKey),
            '|description=', slots(t.description),
            '|bonus=', slots(t.bonus),
            '|form1=', value(t.form1),
            '|x1=', value(t.x1),
            '|x2=', value(t.x2),
            '|form2=', value(t.form2),
            '|y1=', value(t.y1),
            '|y2=', value(t.y2),
            '|cooldown=', value(t.cooldown),
            '|actionTime=', value(t.actionTime),
            '|manaCost=', value(t.manaCost),
            '|enhancement=', slots(t.enhancement),
            '}}',
        })
    end
    -- preprocess, or the calls are returned as text and nothing is stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- A talent's note, level cap or source from Data:Talent notes (the TalentNotes
-- table): the row naming this page first, then the `*` row. Returned through
-- frame:preprocess, so tags in the text (<math>, <ref>) render in this page's
-- own parse; a #cargo_query renders them apart, and they reach the page as
-- `UNIQ--math` markers.
--
--   {{#invoke:Talent|note|Note|<NameKey>}}   Note, Max or Source
local NOTE_FIELDS = { Note = true, Max = true, Source = true }

function p.note(frame)
    local field = mw.text.trim(frame.args[1] or '')
    local key = mw.text.trim(frame.args[2] or '')
    if not NOTE_FIELDS[field] or key == '' or key:find("'", 1, true) then
        return ''
    end
    local pages = "Page='*'"
    local page = mw.title.getCurrentTitle().text
    if not page:find("'", 1, true) then
        pages = "(Page='*' OR Page='" .. page .. "')"
    end
    local rows = mw.ext.cargo.query('TalentNotes', field, {
        where = "NameKey='" .. key .. "' AND " .. pages .. ' AND ' .. field .. " LIKE '_%'",
        orderBy = 'Page DESC',
        limit = 1,
    })
    local one = rows[1] and rows[1][field]
    if one == nil or one == '' then
        return ''
    end
    -- Text that opens with list or table markup starts its own line, as the
    -- query's rendering did; <nowiki/> keeps the line break when a template
    -- trims the argument it arrives in.
    if one:find('^[%*#:;]') or one:sub(1, 2) == '{|' then
        one = '<nowiki/>\n' .. one
    end
    return frame:preprocess(one)
end

function p.talents()
    return #data.talents
end

-- A tab ------------------------------------------------------------------

-- The modules p.tab draws with. Named here so a sandbox copy can draw with the
-- sandbox copies of them.
local MODULES = {
    tabs = 'Module:TalentTab/data.json',
    table = 'Module:GameTable',
    perLevel = 'Module:PerLevel',
}

-- One of the game's scalings as a Module:PerLevel curve: what the text's `{`
-- (the first scaling) or `}` (the second) is at each level. `bigBase` is x1
-- plus x2 a level; `add` with no x2 and `addDECAY` are x1 a level (the latter
-- only to level 50,000). Nil for no scaling, and for one Module:PerLevel cannot
-- write (`add` with an x2, `reduce`).
local function curve(form, x1, x2)
    if form == 'decay' or form == 'decayMulti' or form == 'intervalAdd' then
        return { kind = form, x1 = x1, x2 = x2 }
    elseif form == 'bigBase' then
        return { kind = 'add', per = x2, base = x1 }
    elseif form == 'addDECAY' then
        return { kind = 'addDecay', per = x1 }
    elseif form == 'add' and (x2 or 0) == 0 then
        return { kind = 'add', per = x1 }
    end
    return nil
end

-- The game marks the two values with `{` and `}`. `_` in a scaling's slot is
-- the game's zero, drawn as 0, as no scaling is.
local MARKS = {
    ['{'] = { 'form1', 'x1', 'x2' },
    ['}'] = { 'form2', 'y1', 'y2' },
}

-- Whether every mark in a talent's text has a curve Module:PerLevel can write.
local function fillable(one)
    for mark, fields in pairs(MARKS) do
        local form = one[fields[1]]
        if tostring(one.description or ''):find(mark, 1, true) and form ~= '' and form ~= '_' and form ~= nil and
            not curve(form, one[fields[2]], one[fields[3]]) then
            return false
        end
    end
    return true
end

-- The tab's slots in the game's order, between `from` and `to`, whose talent
-- the game has named. The tab is matched by its name, ignoring case.
local function tabSlots(class, from, to)
    local byId = {}
    for _, one in ipairs(data.talents) do byId[one.id] = one end
    local wanted = mw.ustring.upper(class)
    local out = {}
    for _, slot in ipairs(mw.loadJsonData(MODULES.tabs).tabs) do
        local one = byId[slot.talentId]
        if (mw.ustring.upper(slot.tab) == wanted or mw.ustring.upper(slot.tabName) == wanted) and
            slot.position >= from and slot.position <= to and one and one.name ~= '' then
            out[#out + 1] = { position = slot.position, talent = one }
        end
    end
    table.sort(out, function(a, b) return a.position < b.position end)
    return out
end

-- Whether a tab is drawn as Template:Talent blocks: a talent on it has a mark
-- Module:PerLevel cannot fill. The special tabs share one page and turn into
-- cards together, so one of them is held while any is.
local function held(class, talents)
    local wanted = mw.ustring.upper(class)
    local special, names = false, {}
    for _, slot in ipairs(mw.loadJsonData(MODULES.tabs).tabs) do
        if slot.special then
            names[slot.tabName] = true
            if mw.ustring.upper(slot.tab) == wanted or mw.ustring.upper(slot.tabName) == wanted then special = true end
        end
    end
    if special then
        talents = {}
        for name in pairs(names) do
            for _, one in ipairs(tabSlots(name, 1, math.huge)) do talents[#talents + 1] = one end
        end
    end
    for _, one in ipairs(talents) do
        if not fillable(one.talent) then return true end
    end
    return false
end

-- Every note, cap and source of the tab's talents from Data:Talent notes (the
-- TalentNotes table), by NameKey and field: a row naming this page over the
-- `*` row, field by field, as p.note reads them. One query for the tab.
local function notesFor(talents)
    local keys = {}
    for _, one in ipairs(talents) do
        local key = one.talent.nameKey or ''
        if key ~= '' and not key:find("'", 1, true) then keys[#keys + 1] = "'" .. key .. "'" end
    end
    local found = {}
    if #keys == 0 then return found end
    local pages = "Page='*'"
    local page = mw.title.getCurrentTitle().text
    if not page:find("'", 1, true) then pages = "(Page='*' OR Page='" .. page .. "')" end
    local rows = mw.ext.cargo.query('TalentNotes', 'NameKey,Page,Note,Max,Source', {
        where = 'NameKey IN (' .. table.concat(keys, ',') .. ') AND ' .. pages,
        limit = 5000,
    })
    for _, row in ipairs(rows) do
        local held = found[row.NameKey] or {}
        found[row.NameKey] = held
        for field in pairs(NOTE_FIELDS) do
            local one = row[field]
            if one ~= nil and one ~= '' and (held[field] == nil or row.Page ~= '*') then held[field] = one end
        end
    end
    return found
end

-- A note's text as this page renders it (see p.note).
local function rendered(frame, one)
    if one == nil or one == '' then return '' end
    if one:find('^[%*#:;]') or one:sub(1, 2) == '{|' then one = '<nowiki/>\n' .. one end
    return frame:preprocess(one)
end

-- A number as {{Numdisplay}} draws it.
local function amount(value)
    return '{{Numdisplay|' .. string.format('%.10f', value):gsub('0+$', ''):gsub('%.$', '') .. '}}'
end

-- A cooldown in hours, minutes and seconds, each part named once it is over 0.
local function duration(seconds)
    local parts = {}
    local hours = math.floor(seconds / 3600)
    local minutes = math.floor((seconds - hours * 3600) / 60)
    local rest = seconds - hours * 3600 - minutes * 60
    for _, part in ipairs({ { hours, 'Hour' }, { minutes, 'Minute' }, { rest, 'Second' } }) do
        if part[1] > 0 then parts[#parts + 1] = amount(part[1]) .. ' ' .. part[2] .. (part[1] > 1 and 's' or '') end
    end
    return table.concat(parts, ' ')
end

-- The icon grid above a tab: five to a row in the tab's order, a row break
-- driven by the slot's position, so a part of a tab lays out as the game's.
local function icons(talents)
    local cells = {}
    for _, one in ipairs(talents) do
        if one.position % 5 == 1 and one.position > 1 and #cells > 0 then cells[#cells + 1] = '</tr><tr>' end
        cells[#cells + 1] = '<td>{{TalentIcon|' .. one.talent.name .. '}}</td>'
    end
    return '<table class="wikitable" style="text-align:center;vertical-align:top;"><tr>' .. table.concat(cells) ..
        '</tr></table>'
end

-- The talents as Template:Talent draws them, one block each in the two-column
-- container: the look of a tab whose text has a mark Module:PerLevel cannot
-- fill.
local function blocks(frame, talents, notes)
    local out = {}
    for _, one in ipairs(talents) do
        local t, note = one.talent, notes[one.talent.nameKey] or {}
        out[#out + 1] = frame:expandTemplate({ title = 'Talent', args = {
            name = t.name, textArr = slots(t.description),
            form1 = value(t.form1), x1 = value(t.x1), x2 = value(t.x2),
            form2 = value(t.form2), y1 = value(t.y1), y2 = value(t.y2),
            cooldown = value(t.cooldown), actiontime = value(t.actionTime), manacost = value(t.manaCost),
            notes = rendered(frame, note.Note), max = rendered(frame, note.Max), source = rendered(frame, note.Source),
        } })
    end
    return '<div class="TalentFlex GenericFlex">' .. table.concat(out) .. '</div>'
end

-- The talents as GameTable cards, five to a row on a wide screen, as the game
-- lays out a tab.
local function cards(frame, talents, notes, caption)
    local T = require(MODULES.table)
    local PerLevel = require(MODULES.perLevel)
    local rows = {}
    for _, one in ipairs(talents) do
        local t, note = one.talent, notes[one.talent.nameKey] or {}
        local fill = {}
        for mark, fields in pairs(MARKS) do
            local found = curve(t[fields[1]], t[fields[2]], t[fields[3]])
            fill[mark] = found and PerLevel.text(found) or '0'
        end
        local max = tonumber(note.Max)
        rows[#rows + 1] = {
            key = t.name,
            maxLevel = max,
            attrs = { name = 'id="' .. mw.uri.anchorEncode(t.name) .. '"' },
            cells = {
                image = '[[File:' .. t.name .. '.png|link=]]',
                name = t.name,
                description = T.text(t.description, fill),
                -- The game ships one without words (`>`), which is not text.
                enhancement = tostring(t.enhancement or ''):find('%a') and t.enhancement or '',
                max = max and amount(max) or rendered(frame, note.Max),
                mana = t.manaCost and amount(t.manaCost) or '',
                action = t.actionTime and (amount(t.actionTime) .. ' Seconds') or '',
                cooldown = t.cooldown and duration(t.cooldown) or '',
                source = rendered(frame, note.Source),
                note = rendered(frame, note.Note),
            },
        }
    end
    return T.draw(frame, {
        name = 'talents', caption = caption, form = 'upgrade', across = 5,
        columns = {
            { id = 'image', head = 'Image', role = 'image' },
            { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description', role = 'long' },
            { id = 'enhancement', head = 'Enhancement', role = 'long' },
            -- A note is a further text line, shown only on a card that has one.
            { id = 'note', head = 'Note', role = 'long' },
            { id = 'max', head = 'Max Level', chip = 'small' },
            { id = 'mana', head = 'Mana Cost', chip = 'small' },
            { id = 'action', head = 'Action Time', chip = 'small' },
            { id = 'cooldown', head = 'Cooldown', chip = 'small' },
            { id = 'source', head = 'Source', role = 'plain', chip = 'big' },
        },
        rows = rows,
    })
end

-- One talent tab: its heading, its icon grid and its talents.
--
--   {{#invoke:Talent|tab|class=<tab>|from=|to=|title=|noheading=|noicons=|iconsonly=|bare=}}
--
-- class is the tab's name, the page's name by default. from and to keep a run
-- of the tab's positions. title is the heading's text before "Talents".
-- noheading drops the heading, noicons the icon grid; iconsonly draws the grid
-- alone, and bare the talents alone. A slot whose talent the game has not
-- named is left out.
function p.tab(frame)
    local args = frame.args
    local function set(name) return mw.text.trim(args[name] or '') ~= '' end
    local class = mw.text.trim(args.class or '')
    if class == '' then class = mw.title.getCurrentTitle().text end
    local talents = tabSlots(class, tonumber(args.from) or 1, tonumber(args.to) or math.huge)
    if #talents == 0 then return '' end
    if set('iconsonly') then return frame:preprocess(icons(talents)) end
    local title = mw.text.trim(args.title or '')
    if title == '' then title = class end
    local out = {}
    if not set('bare') then
        if not set('noheading') then out[#out + 1] = '<h2>' .. title .. ' Talents</h2>' end
        if not set('noicons') then out[#out + 1] = icons(talents) end
    end
    local notes = notesFor(talents)
    if held(class, talents) then
        out[#out + 1] = blocks(frame, talents, notes)
        return frame:preprocess(table.concat(out, '\n'))
    end
    return frame:preprocess(table.concat(out, '\n')) .. '\n' .. cards(frame, talents, notes, title .. ' Talents')
end

return p