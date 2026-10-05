-- Stores the Talents Cargo table from Module:Talent/data.json.
--
-- The data page is written by IdleonWikiBot from the game's files and must not
-- be edited. This module is presentation and glue, and is safe to edit.
--
--   p.store    one TalentStore per talent. Called by Data:Talents.
--   p.talents  how many talents the data holds.
--   p.note     a talent's note, cap or source. Called by Template:TalentTable/row.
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

return p