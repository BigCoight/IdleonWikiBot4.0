-- Shared drawing for the tables IdleonWikiBot publishes as Module:X/data.json.
--
-- A subject's module (Module:Bubba, Module:Orion, ...) loads its own data and
-- builds rows; this library draws them, fills the game's marks, writes every
-- amount as {{Numdisplay}} does, and joins the editors' notes from the
-- subject's Data:X Notes page. It is presentation, and safe to edit.
--
-- Notes are TableNote calls, one per note, read through Module:Notes:
--   {{TableNote|<table>|<row>|<column>=<text shown instead>|note=<Notes cell>}}
-- <table> is the name a subject gives the table, <row> the row's key (a name
-- as the game spells it, or a number), <column> one of the table's column ids.

local Numbers = require('Module:NumberFormater')
local Notes = require('Module:Notes')
local V = require('Module:Values')

-- Default titles: "<module>|<table name>" (a board's id) to the title a table
-- drawn without a caption takes; a `*` in a key matches any run of text
-- ("Arcade|bucket*"). An article's |caption= stands over it.
local TITLES = 'Module:GameTable/titles.json'

local function defaultTitle(frame, name)
    local ok, titles = pcall(mw.loadJsonData, TITLES)
    if not ok or not titles or not frame then return nil end
    local key = (frame:getTitle() or ''):gsub('^Module:', '') .. '|' .. tostring(name or '')
    if titles[key] then return titles[key] end
    for pattern, title in pairs(titles) do
        if pattern:find('*', 1, true) then
            local lua = '^' .. pattern:gsub('[%^%$%(%)%%%.%[%]%+%-%?]', '%%%0'):gsub('%*', '.*') .. '$'
            if key:match(lua) then return title end
        end
    end
    return nil
end

local p = {}

--- An amount as {{Numdisplay}} draws it: the game's notation, the full figure
--- on hover. `nil` is a dash.
function p.amount(value)
    if value == nil then return '&mdash;' end
    local text = string.format('%.10f', value):gsub('0+$', ''):gsub('%.$', '')
    return Numbers.formatnumberwithtootip(text)
end

--- A dated row's attributes: the times its day starts and ends, in seconds
--- since 1970 (UTC), for the row's `line`. The GameTableDates gadget ticks the
--- row the reader's clock falls in.
function p.dated(from, to)
    return string.format(' data-gt-from="%d" data-gt-to="%d"', from, to)
end

--- The cell of a dated row the gadget ticks today in; `shown` is how many rows
--- the reader sees, today's first (the rest are hidden). With no row for today,
--- or no JavaScript, nothing is ticked and every row shows.
function p.today(shown)
    return string.format('<span class="gt-today" data-gt-shown="%d"></span>', shown)
end

--- A probability (0 to 1) as {{Chancedisplay}} draws it: "1 in N", the
--- percentage on hover. 0 or nil is a dash: the template writes 0 as "1 in INF".
--- Written out in full, since the template refuses exponent notation, and to
--- every significant digit: a fixed count of decimals rounds a chance below
--- 1e-15 (a late crop's evolution) to 0.
function p.chance(value)
    if value == nil or value <= 0 then return '&mdash;' end
    local lead, rest, exponent = string.format('%.14e', value):match('^(%d)%.(%d+)e([-+]%d+)$')
    exponent = tonumber(exponent)
    local text
    if exponent >= 0 then
        text = string.format('%.15f', value):gsub('0+$', ''):gsub('%.$', '')
    else
        text = ('0.' .. string.rep('0', -exponent - 1) .. lead .. rest):gsub('0+$', '')
    end
    return '{{Chancedisplay|' .. text .. '}}'
end

--- The game's text as a table draws it. `fill` maps a mark to its text:
--- `['{'] = '+{10 per level}'`-style strings are the subject's to build. A mark
--- with no fill that the game fills from a save is X. `@` is a line break,
--- a run of them one, none at either end. A line with no Latin letter or digit
--- in it (the game's picture glyphs, 貴貯) is left out. `screen`, where given,
--- names the screen that writes the text, and its glyphs are drawn (p.glyphs).
--- `marks`, where given, are further characters the screen fills ('|').
function p.text(text, fill, screen, marks)
    fill = fill or {}
    local class = '[{}%$~%^#%]' .. (marks and marks:gsub('[%^%]%%%-]', '%%%0') or '') .. ']'
    -- One pass over the game's text, so a filled mark's own braces are never
    -- read as marks.
    local out = tostring(text or ''):gsub(class, function(mark) return fill[mark] or 'X' end)
    local lines = {}
    for line in mw.text.gsplit(out, '@', true) do
        line = mw.text.trim(line)
        if line:find('[%w]') then lines[#lines + 1] = line end
    end
    return p.glyphs((table.concat(lines, '<br>'):gsub('%s+', ' ')), screen)
end

--- The game's picture glyphs in finished wikitext, drawn as the wiki draws
--- them for a text the screen `screen` writes (Module:Glyphs/data.json names
--- each screen's font). An icon is its picture at its own size, a letter
--- glyph is its letter, and a text written wholly in glyphs is one picture. A
--- character with no rule for the screen's font stays as it is. Call it last:
--- it changes no ASCII, so a helper's marks and line breaks are done first and
--- cannot reach into the [[File:]] links it writes.
function p.glyphs(text, screen)
    text = tostring(text or '')
    if not text:find('[\227-\239]') then return text end
    local map = mw.loadJsonData('Module:Glyphs/data.json')
    local function picture(drawn)
        return '[[File:' .. drawn.file .. '|middle|link=|alt=' .. drawn.alt .. ']]'
    end
    local whole = map.wholes[mw.text.trim(text)]
    if whole then return picture(whole) end
    -- A font's number is a key of `fonts`; JSON decoding makes it a number.
    local number = map.screens[screen]
    local font = number and (map.fonts[number] or map.fonts[tostring(number)])
    if not font then return text end
    return (text:gsub('[\227-\239][\128-\191][\128-\191]', function(character)
        local drawn = font[character]
        if not drawn then return character end
        if drawn.file then return picture(drawn) end
        return drawn.text
    end))
end

--- The game's text without the lines that report the player's running total
--- ("Total bonus: +}%", "Cost resets in ..."): the wiki has no save to fill them
--- from. Lines are the game's @-separated ones.
function p.withoutTotals(text)
    local kept = {}
    for line in mw.text.gsplit(tostring(text or ''), '@', true) do
        local trimmed = mw.ustring.lower(mw.text.trim(line))
        if not (trimmed:find('^total bonus') or trimmed:find('^cost resets in')) then
            kept[#kept + 1] = line
        end
    end
    return table.concat(kept, '@')
end

--- A name as a table shows it: the game's own, except one it writes wholly in
--- capitals (TRUE ZEN), which is written with each word capitalised. A Roman
--- numeral (III) stays in capitals.
function p.name(text)
    text = tostring(text or '')
    if text:find('%l') then return text end
    return (text:lower():gsub("(%w)([%w']*)", function(first, rest)
        if (first .. rest):find('^[ivx]+$') then return (first .. rest):upper() end
        return first:upper() .. rest
    end))
end

--- The fill the game's screens use for a bonus value before the player's own
--- multipliers: { is the value, } the value as a multiplier (1 + value / 100),
--- # nothing.
function p.base(value)
    return {
        ['{'] = V.figure(value),
        ['}'] = V.figure(1 + value / 100),
        ['#'] = '',
    }
end

--- A map's name as {{Area}} draws it: a link to its place on the Worlds page,
--- with the world map on hover. Nothing for no name.
function p.area(name)
    if not name or name == '' then return '' end
    return '{{Area|' .. name .. '}}'
end

--- A value for an HTML attribute: quotes, angle brackets and ampersands escaped.
local function attribute(text)
    return mw.text.encode(tostring(text), '<>&"')
end

--- Cost lines a row's level box drives (the GameCalculator gadget): the next
--- level's cost, the cost spent to reach the level and the cost from it to the
--- most levels, each from the row's cost formula on L (the bot's `costFormula`,
--- in the gadget's language). Until a level is typed the block shows `today`,
--- the row's own cost text; without the gadget the lines stay hidden.
---   formula  the cost of the next level at level L (required)
---   max      the most levels: no "To max" line without one
---   format   how a cost is written: 'game' (the ladder), 'full' (commas) or
---            'coins' (the game's coins), as the row's own cost column writes it
---   today    the row's cost text while no level is typed
---   note     a line under the costs ('Before discounts')
---   unit     what a cost is counted in, after each figure: 'x Femur' writes
---            1.38 Kx Femur, a quantity before its item
---   from     the least level, had without buying it: spent counts from it
---   lines    in place of the three: a list of { label, what }, what one of
---            'next', 'spent' and 'tomax' ({ { 'Lvl Up Chance', 'next' } })
---   prefix   before each figure: '1 in ' for a chance written as tries
function p.costs(spec)
    -- Levels below `from` are had without buying them (an item found at level 1):
    -- they cost nothing in what is spent.
    local formula = spec.formula
    if spec.from and spec.from > 0 then
        formula = 'ifless(L, ' .. string.format('%d', spec.from) .. ', 0, ' .. formula .. ')'
    end
    local function line(label, what)
        return "<span class=\"gt-calc-line\" style=\"display:block\">'''" .. label .. ":''' " .. (spec.prefix or '') ..
            '<span class="gt-calc-cost" style="display:inline" data-cost-what="' ..
            what .. '" data-cost-formula="' .. attribute(formula) .. '"' ..
            (spec.max and (' data-cost-max="' .. string.format('%d', spec.max) .. '"') or '') ..
            ' data-cost-format="' .. (spec.format or 'game') .. '"></span>' .. (spec.unit or '') .. '</span>'
    end
    local lines = {}
    if spec.lines then
        for _, one in ipairs(spec.lines) do lines[#lines + 1] = line(one[1], one[2]) end
    else
        lines = { line('Next Level', 'next'), line('Spent', 'spent') }
        if spec.max then lines[#lines + 1] = line('To Max', 'tomax') end
    end
    if spec.note then lines[#lines + 1] = '<small style="display:block">' .. spec.note .. '</small>' end
    -- Not gt-cost or gt-costs: those are the card foot's own classes (Template:GameTable/styles.css).
    return '<span class="gt-calc-block"><span class="gt-calc-today">' .. (spec.today or '') .. '</span>' ..
        '<span class="gt-calc-lines" style="display:none">' .. table.concat(lines) .. '</span></span>'
end

--- A box over a per-level table (the GameCalculator gadget): a number N, and each
--- output at N from its formula on L (the bot's, in the gadget's language), past
--- the listed rows too. Adds the gadget's category, which loads it.
---   name     the table's name: the box is at<name>, its outputs at<name>_<n>
---   label    the box's label ('Showdown')
---   min      the least N (default 1)
---   outputs  a list of { label, formula, format ('game', 'full', 'coins' or
---            'pick'), choices (pick: the texts by index), note (what it shows
---            until a number is typed: its formula in words) }
---   page     a page field: no calculator of its own, so the table's formula
---            cells read the box by name
---   intro    a line above the box; hint: a small line under it
---   placeholder  what the empty box reads (default 'N')
function p.atLevel(spec)
    local box = 'at' .. tostring(spec.name):gsub('[^%w_]', '_')
    -- Each part an inline block, so a narrow screen wraps between parts, never inside one;
    -- a box whose outputs show their formulas in words (notes) gives each its own line.
    local lined = false
    for _, output in ipairs(spec.outputs) do if output.note then lined = true end end
    local part = lined and '<div>' or '<span style="display:inline-block;margin:0 1em 0.25em 0">'
    local close = lined and '</div>' or '</span>'
    local out = { '<div class="gt-at ' .. (spec.page and 'gt-page-input' or 'gtc-container') .. '" style="margin:0.5em 0">',
        spec.intro and ('<div>' .. spec.intro .. '</div>') or '',
        part .. "<span class=\"gt-level\">'''" .. spec.label .. "''' <span class=\"gtc-field\" id=\"gtc-field-" .. box ..
        '" data-calculator-type="number" data-calculator-placeholder="' .. (spec.placeholder or 'N') ..
        '" data-calculator-min="' ..
        string.format('%d', spec.min or 1) .. '" data-calculator-size="6"' ..
        ' style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4"></span></span>' .. close }
    for at, output in ipairs(spec.outputs) do
        local choices = output.choices and (' data-calculator-choices="' .. attribute(mw.text.jsonEncode(output.choices)) .. '"') or ''
        local note = output.note and (' data-calculator-note="' .. attribute(output.note) .. '">' ..
            mw.text.nowiki(output.note)) or '>'
        out[#out + 1] = part .. "'''" .. output.label .. ":''' <span class=\"gtc-field\" id=\"gtc-field-" .. box .. '_' .. at ..
            '" data-calculator-type="plain" data-calculator-formula="atlevel(' .. box .. ', ' .. attribute(output.formula) ..
            ')" data-calculator-format="' .. (output.format or 'game') .. '"' .. choices .. note .. '</span>' .. close
    end
    if spec.hint then out[#out + 1] = '<div><small>' .. spec.hint .. '</small></div>' end
    out[#out + 1] = '</div>[[Category:Pages using gadget GameCalculator]]'
    return table.concat(out)
end

-- A declared table's box (its data page's atLevel) as p.atLevel takes it.
local function declaredBox(box)
    local outputs = {}
    for at, output in ipairs(box.outputs) do
        outputs[#outputs + 1] = { label = output[1], formula = output[2], note = box.notes and box.notes[at] }
    end
    -- A box that writes its formulas in words names what it counts in its empty box too.
    return { name = box.name, label = box.label, min = box.least, outputs = outputs, page = box.page,
        intro = box.intro, hint = box.hint, placeholder = box.notes and box.label or nil }
end

-- A declared table with its box: above it, or inside its section box under the
-- head (inside), where the box's text sits within the border.
local function withBox(frame, drawn, box)
    local panel = frame:preprocess(p.atLevel(declaredBox(box)))
    if box.inside then
        local open = '<div class="mw-collapsible-content">\n'
        local at = drawn:find(open, 1, true)
        if at then
            local after = at + #open
            return drawn:sub(1, after - 1) .. '<div class="gt-at-inside">' .. panel .. '</div>\n' .. drawn:sub(after)
        end
    end
    return panel .. drawn
end

--- `+{% Build Rate` with 10 per level: `+{10 per level}% Build Rate`, written by
--- Module:PerLevel so the GameCalculator gadget can compute it from a level box.
function p.perLevel(value)
    return require('Module:PerLevel').text({ kind = 'add', per = value })
end


--- A reader of one subject's notes page. `get(table, row)` returns the note's
--- arguments (and records the row as drawn); `problems(table)` returns error
--- lines for unreadable calls and for notes on `table` that matched no row.
--- `template`, where given, is a note template of a subject's own
--- ({{TalentNote|<row>|...}}): its first argument is the row, for every table.
function p.notes(page, template, layout)
    -- A template of the subject's own keys its notes by the row alone, unless it
    -- is laid out as TableNote is (list, row, arguments). A number of arguments
    -- (`layout`) names a note by that many of the row's fields, in order.
    local count = type(layout) == 'number' and layout or nil
    local own = count or (template and template ~= 'TableNote' and not layout)
    local read = Notes.read(page, template or 'TableNote')
    local by, used, asked = {}, {}, {}
    for _, one in ipairs(read.notes) do
        local key
        if count then
            local parts = {}
            for at = 1, count do parts[at] = one.args[at] or '' end
            key = '*|' .. table.concat(parts, '|')
        else
            key = own and ('*|' .. (one.args[1] or '')) or ((one.args[1] or '') .. '|' .. (one.args[2] or ''))
        end
        by[key] = one.args
    end
    local reader = {}
    local function keyOf(tableName, row) return (own and '*' or tableName) .. '|' .. tostring(row) end
    -- A note on a row the call leaves out is marked read and no more.
    function reader.mark(tableName, row) used[keyOf(tableName, row)] = true end
    function reader.get(tableName, row)
        local key = keyOf(tableName, row)
        used[key] = true
        if count then asked[key:match('^(.*)|[^|]*$') or key] = true end
        return by[key]
    end
    function reader.problems(tableName)
        local out = {}
        for _, problem in ipairs(read.problems) do
            out[#out + 1] = '<span class="error">' .. page .. ', ' .. problem .. '</span>'
        end
        -- A note template of the subject's own serves several tables: a note one
        -- table does not draw may be another's. One named by several fields is
        -- reported where the rows drawn share all but its last.
        if own and not count then return out end
        local stray = {}
        for key, _ in pairs(by) do
            local mine
            if count then mine = asked[key:match('^(.*)|[^|]*$') or key] else
                mine = key:sub(1, #tableName + 1) == tableName .. '|' end
            if mine and not used[key] then stray[#stray + 1] = key end
        end
        table.sort(stray)
        for _, key in ipairs(stray) do
            out[#out + 1] = '<span class="error">' .. page .. ': ' .. (count and template or 'TableNote') .. ' ' ..
                mw.text.nowiki(count and key:sub(3) or key) .. ' matches no row</span>'
        end
        return out
    end
    return reader
end

-- The forms a table takes (Template:GameTable/styles.css). Each table is drawn
-- once and restyled by width, so a field the Calculator gadget finds by id
-- exists once on the page.

-- The text a cell shows, without links, files, tags or templates.
local function plain(cell)
    local s = tostring(cell or '')
    s = s:gsub('&mdash;', '—')
    s = s:gsub('%[%[File:[^%]]*%]%]', ''):gsub('%[%[[^|%]]*|([^%]]*)%]%]', '%1'):gsub('%[%[([^%]]*)%]%]', '%1')
    -- A colour swatch, a gadget's field and a dated row's today mark show with no text of their own.
    s = s:gsub('<span class="gt%-swatch"', 'X%0'):gsub('<span class="gtc%-field"', 'X%0'):gsub('<span class="gt%-today"', 'X%0')
    s = s:gsub('<[^>]*>', ''):gsub('{{[^}]*}}', 'X'):gsub('&[%w#]+;', ' ')
    return mw.text.trim(s)
end

local function isImage(cell)
    return tostring(cell or ''):match('^%s*%[%[File:[^%]]*%]%]%s*$') ~= nil
end

local function isNumber(cell)
    local s = plain(cell)
    return s == '' or s == '—' or s:match('^[%+%-]?[%d%.,]+%s*[KMBTQE%d%%x]*$') ~= nil
end

-- A field with no data: empty, or only a dash.
local function emptyCell(cell)
    local s = plain(cell)
    return s == '' or s == '—'
end

-- A head as a card labels it: without the cell attributes written before it
-- (`colspan="2" | Upgrade`, `style="width:5%"|GP`).
local function headText(head)
    head = mw.text.trim(tostring(head or ''))
    local rest = head:match('^[^|{%[]*=[^|{%[]*|(.*)$')
    return mw.text.trim(rest or head)
end

-- Words in a field's head that mark it as a cost or a material.
local COSTLY = { 'cost', 'price', 'currency', 'item', 'liquid', 'material', 'ingredient', 'recipe', 'requirement' }

-- Whether an upgrade card's field is big (a cost, a material, a list),
-- drawn at the card's foot, or small (a number, a level, a word), drawn as
-- a chip under the name. A column's `chip = 'big'` or `'small'` decides
-- where the rule reads it wrongly.
local function bigField(column, cell)
    if column.chip == 'big' then return true end
    if column.chip == 'small' then return false end
    local head = mw.ustring.lower(plain(headText(column.head)))
    for _, word in ipairs(COSTLY) do
        if head:find(word, 1, true) then return true end
    end
    local s = tostring(cell or '')
    -- A list of lines, or a named thing: an item, or a picture with a name.
    if s:find('<br', 1, true) or s:find('\n', 1, true) then return true end
    if s:find('{{ItemDisplay', 1, true) or s:find('{{Icons|[^}]*text=') then return true end
    local letters = plain(s):gsub('[^%a]', ''):gsub('^[KMBTQEx]+$', '')
    return s:find('[[File:', 1, true) ~= nil and #letters >= 3
end


-- A row's cells with the editors' notes applied, and the note itself. On a card
-- (onCard) a note= with no Notes column is left for the card to place.
local function noted(spec, row, onCard)
    local note = spec.notes and spec.notes.get(spec.name, row.noteKey or row.key) or nil
    if not note then return row.cells, nil end
    local cells, hasNote = {}, false
    for _, column in ipairs(spec.columns) do
        if column.id == 'note' then hasNote = true end
        local cell = row.cells[column.id]
        -- <column>= replaces the cell (a title, a picture, a value), except in a
        -- column whose own part reads that argument (noted): the part draws it,
        -- linked or formatted as its kind says. <column>_tip= adds a tooltip.
        local drawsIt = column.notedBy == true or column.notedBy == spec.name
        if not drawsIt and note[column.id] and note[column.id] ~= '' then cell = note[column.id] end
        local tip = note[column.id .. '_tip']
        if tip and tip ~= '' then cell = (cell or '') .. '{{Tooltip|' .. tip .. '|*}}' end
        cells[column.id] = cell
    end
    -- note= with no Notes column: under the row's first cell, which on a card
    -- is its picture, so a card places it itself.
    if not onCard and not hasNote and note.note and note.note ~= '' and spec.columns[1] then
        local first = spec.columns[1].id
        cells[first] = (cells[first] or '') .. '<div class="gt-note">' .. note.note .. '</div>'
    end
    return cells, note
end

-- Each column's role, read from the first rows with the editors' notes
-- applied: image (pictures only), long (running text), number, or plain.
-- `title` is the first plain column (a name), none where the table has no
-- such column; `filled` the columns with a value in any row, a value a note
-- gives included.
local ROLES = { image = true, long = true, number = true, plain = true }

local function roles(spec)
    local role, title, filled = {}, nil, {}
    local rows = {}
    for _, row in ipairs(spec.rows) do
        if not row.raw then rows[#rows + 1] = (noted(spec, row)) end
    end
    for _, column in ipairs(spec.columns) do
        local images, numbers, count, length = true, true, 0, 0
        for at, cells in ipairs(rows) do
            local cell = cells[column.id]
            -- A picture fills its cell, though it has no text.
            if not emptyCell(cell) or tostring(cell or ''):find('[[File:', 1, true) then filled[column.id] = true end
            if at <= 12 and cell and cell ~= '' then
                count = count + 1
                images = images and isImage(cell)
                numbers = numbers and isNumber(cell)
                length = length + #plain(cell)
            end
        end
        local kind = 'plain'
        -- A column's own role (`role = 'long'`) stands over the measurement,
        -- which reads text before templates expand ({{ItemDisplay|...}}).
        if ROLES[column.role] then kind = column.role
        elseif count > 0 and images then kind = 'image'
        elseif count > 0 and length / count > 30 then kind = 'long'
        elseif count > 0 and numbers then kind = 'number' end
        role[column.id] = kind
        if not title and kind == 'plain' then title = column.id end
    end
    return role, title, filled
end

local FORMS = { table = true, upgrade = true, numbers = true }

-- Words that make a row's first cell a step, not a name (Level 3, Tier 2).
local STEPS = { 'level', 'lv', 'lvl', 'tier', 'wave', 'rank', 'stage', 'floor', 'day', 'week', 'round' }

-- The words a cell shows, a template read as the text it draws: its text=,
-- or its last argument ({{ItemDisplay|Copper Ore}}, {{Numdisplay|1}}).
local function shownText(cell)
    local s = tostring(cell or ''):gsub('{{([^{}]*)}}', function(inner)
        return inner:match('|%s*text%s*=%s*([^|]*)') or inner:match('|%s*([^|=]*)%s*$') or ''
    end)
    return plain(s)
end

-- Whether a table's rows lead with a name: the first headed column that is
-- not a picture names the row, and its cells are short words, never a
-- number, a quantity or a step.
local function leadsWithName(spec, role, title)
    local first
    for _, column in ipairs(spec.columns) do
        if column.head and role[column.id] ~= 'image' then first = column.id break end
    end
    if not first or first ~= title then return false end
    -- Every row is read for a blank name (a row continuing the one above: a
    -- grouped table); the first 12 for the name's form.
    local seen = 0
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local s = shownText(row.cells[title])
            if s == '' then return false end
            if seen < 12 then
                -- An editor's note in brackets beside the name does not count.
                local bare = mw.text.trim((s:gsub('%b()', '')))
                if not mw.ustring.find(bare, '^%a') or mw.ustring.len(bare) > 40 then return false end
                local word = mw.ustring.lower(mw.ustring.match(s, '^(%a+)') or '')
                for _, step in ipairs(STEPS) do
                    if word == step and mw.ustring.find(s, '^%a+%.?%s*%d') then return false end
                end
                seen = seen + 1
            end
        end
    end
    return seen > 0
end

-- Whether a raw row is data (cells of its own) rather than a group heading.
local function rawData(spec)
    for _, row in ipairs(spec.rows) do
        if row.raw and (row.raw:find('||', 1, true) or select(2, row.raw:gsub('\n[|!]', '')) > 1) then
            return true
        end
    end
    return false
end

-- The form: the article's `style=` over the subject's `form` over the rule.
-- The rule keeps a table where cards would not help: entries side by side,
-- columns without headings, one column, rows that are levels or steps, or
-- two columns; a text column, or a row that leads with a name and has two
-- fields or more, makes upgrade cards; numbers otherwise make number cards.
local function formOf(frame, spec, role, title)
    local style = frame and frame.args and frame.args.style
    if style and FORMS[style] then return style end
    if spec.form and FORMS[spec.form] then return spec.form end
    if (spec.perRow or 1) > 1 or spec.head == false then return 'table' end
    -- A table with no rows keeps its headings, so a reader sees it is empty.
    local any = false
    for _, row in ipairs(spec.rows) do
        if not row.raw then any = true break end
    end
    if not any then return 'table' end
    local columns, unnamed, long = 0, 0, false
    for _, column in ipairs(spec.columns) do
        if column.head then
            columns = columns + 1
            if headText(column.head) == '' and role[column.id] ~= 'image' then unnamed = unnamed + 1 end
        end
        if role[column.id] == 'long' then long = true end
    end
    if unnamed > 1 or columns <= 1 then return 'table' end
    if long then return 'upgrade' end
    if columns >= 3 and title and leadsWithName(spec, role, title) and not rawData(spec) then return 'upgrade' end
    if columns <= 3 then return 'table' end
    return 'numbers'
end

-- A raw row (a group's heading) as text: its last cell's content.
local function rawText(raw)
    local text = tostring(raw):gsub('^|%-[^\n]*\n', '')
    -- A note writes the cell's pipes as {{!}}.
    text = text:gsub('{{!}}', '|')
    text = text:gsub('^%s*[!|]%s*', '')
    -- A cell's attributes before its own | (colspan="5" style="…" |text) are not text.
    local rest = text:match('^[^|%[{\n]-=[^|%[{\n]*|([^|].*)$')
    if rest then text = rest end
    return headText(text)
end

-- A column's card slot: where the card look places its cell. `card = 'head'`
-- (the picture, then the name with its level box), 'chips' (a labelled chip
-- each, under the name), 'body' (running text), 'fields' (a labelled line
-- each) or 'foot' (labelled, pinned to the card's bottom, so the feet of a row
-- of cards line up). A table places its cards by
-- slot once any column names one (gt-slots); a column naming none then takes
-- its role's: a picture or the name the head, running text the body, any
-- other the fields. A table naming none keeps the card look's own placement.
local SLOTS = { head = true, chips = true, body = true, fields = true, foot = true }

-- Whether a table places its cards by slot, and whether any column is a chip.
local function slotted(spec)
    local any, chips = false, false
    for _, column in ipairs(spec.columns) do
        if SLOTS[column.card] then any = true end
        if column.card == 'chips' then chips = true end
    end
    return any, chips
end

local function slotOf(column, role, title)
    if SLOTS[column.card] then return column.card end
    if column.id == title or role[column.id] == 'image' then return 'head' end
    if role[column.id] == 'long' then return 'body' end
    return 'fields'
end

local function cellClass(column, role, title)
    local classes = {}
    if column.id == title then classes[#classes + 1] = 'gt-title' end
    if role[column.id] == 'number' then classes[#classes + 1] = 'gt-num' end
    if role[column.id] == 'image' then classes[#classes + 1] = 'gt-img' end
    if role[column.id] == 'long' then classes[#classes + 1] = 'gt-long' end
    return table.concat(classes, ' ')
end

-- A table (form table), or number cards (form numbers: the same table, each
-- cell carrying its column's name, shown as a card on a narrow screen).
--- Level boxes (the GameCalculator gadget). A row whose cells hold a per-level
--- fill (Module:PerLevel's span.gt-per, counted by level) gets one level box;
--- the gadget turns every fill in the row into its value at that level. The box
--- is lvl<row key> (letters, digits and _), unique in its table, so a note's
--- GameCalculator formula can read it; a row whose cell holds a formula naming
--- its box gets the box too, fill or not. A row's maxLevel caps it; it starts
--- at 0. `level = false` in the spec, or `|level=no` on the #invoke, draws none.
local function levelNames(frame, spec)
    local wanted = spec.level ~= false
    local asked = frame and frame.args and frame.args.level
    if asked == 'no' or asked == '0' or asked == 'false' then wanted = false end
    local names, used, any = {}, {}, false
    if not wanted then return names, false end
    for at, row in ipairs(spec.rows) do
        if not row.raw then
            local cells = noted(spec, row)
            local name = 'lvl' .. tostring(row.key or at):gsub('[^%w_]', '_')
            local fill, counted = false, {}
            for _, column in ipairs(spec.columns) do
                local cell = tostring(cells[column.id] or '')
                for span in cell:gmatch('<span class="gt%-per"[^>]*>') do
                    local counter = span:match('data%-counter="([^"]*)"')
                    if not counter or counter == 'level' then fill = true else counted[counter] = true end
                end
                if cell:find('<span class="gt-calc-cost"', 1, true) then fill = true end
                if cell:find('formula', 1, true) and cell:find('%f[%w_]' .. name .. '%f[^%w_]') then fill = true end
            end
            -- A row whose fills all count one thing other than the level (a card's
            -- tier) gets a box for that thing, named for it; a row that mixes the
            -- two keeps its level box, and its counted fills stay as written.
            local only = next(counted)
            if not fill and only and next(counted, only) == nil then
                fill = true
                row.counter = only
                if not row.placeholder then row.placeholder = (only:gsub('^%l', string.upper)) end
            end
            if fill then
                if used[name] then name = name .. '_' .. at end
                used[name], names[row], any = true, name, true
            end
        end
    end
    return names, any
end

-- The box is an input shaped like a chip: the chip's border, radius, surface
-- colour and font size, the placeholder Lv while empty. It holds as many digits
-- as the row's max level has (3 without a max), plus the room Chrome keeps for
-- the number arrows; the gadget copies the field's style onto the input. On a
-- card it is floated to the head's top right corner, before the name, so a name
-- too long to fit beside it wraps below it while the picture stays top left;
-- in a table it sits on the title's line at the cell's right (see titled).
local PLACES = {
    card = ';float:right;margin:0 0 4px 8px',
    float = ';float:right;margin:0 0 2px 6px',
}

local function levelBox(name, row, place)
    local max = row.maxLevel and string.format('%d', row.maxLevel)
    local digits = row.digits or math.max(2, max and #max or 3)
    return '<span class="gt-level" style="flex-shrink:0;font-size:0.85em' ..
        (PLACES[place] or '') .. '">' ..
        '<span class="gtc-field" id="gtc-field-' .. name ..
        '" data-calculator-type="number" data-calculator-placeholder="' .. (row.placeholder or 'Lv') ..
        '" data-calculator-min="' ..
        string.format('%d', row.minLevel or 0) .. '"' ..
        (max and (' data-calculator-max="' .. max .. '"') or '') ..
        ' style="width:calc(' .. digits .. 'ch + 30px);box-sizing:border-box;font:inherit;font-weight:bold;' ..
        'color:inherit;background-color:var(--base-1);border:1px solid var(--contrast-3);border-radius:12px;' ..
        'padding:1px 4px 1px 8px;line-height:1.4"></span></span>'
end

-- A table's title cell with its row's box on the title's line. A cell of one
-- line (a name) is a flex row, the name then the box, so the column widens to
-- hold both, and the box wraps below the name where the column is too narrow
-- for both; a cell of several lines (a whole card) has the box floated right
-- before its text, beside its first line.
local function titled(cell, level, row)
    if cell:find('<br', 1, true) or cell:find('\n', 1, true) then
        return levelBox(level, row, 'float') .. cell
    end
    return '<div style="display:flex;flex-wrap:wrap;align-items:flex-start;gap:6px"><div style="flex:1">' .. cell ..
        '</div>' .. levelBox(level, row) .. '</div>'
end

-- A column's class name, on the tables a subject module draws: gt-col-<id>,
-- for the subject's own stylesheet.
local function hook(spec, id)
    if not spec.hooks or not id then return '' end
    return ' gt-col-' .. tostring(id)
end

-- A raw row as the card look reads it, part by part (a group's heading of two
-- rows is one raw row): one cell across the table, a heading (!) or a plain
-- cell (|), is a group heading (gt-group); a heading a column is a sub-heading
-- (gt-subhead), whose words become the labels of the rows under it; any other
-- row is left as it is.
local function rawLines(raw, columns, labels)
    local out = {}
    for part in (raw .. '\n|-\n'):gmatch('(.-)\n|%-\n') do
        local class
        local first = part:sub(1, 1)
        if first == '!' or first == '|' then
            local bar = first .. first
            local cells = {}
            for cell in (part:sub(2):gsub('\n' .. first, bar) .. bar):gmatch('(.-)' .. bar) do cells[#cells + 1] = cell end
            if #cells == 1 then
                class = 'gt-group'
            elseif first == '!' and #cells == #columns and not part:find('colspan', 1, true) then
                class = 'gt-subhead'
                for at, column in ipairs(columns) do labels[column.id] = headText(cells[at]) end
            end
        end
        out[#out + 1] = '|-' .. (class and (' class="' .. class .. '"') or '')
        out[#out + 1] = part
    end
    return out
end

local function drawTable(frame, spec, role, title, filled, cards)
    local levels, anyLevel = spec.levels or {}, spec.anyLevel
    local slots, chips = false, false
    if cards then slots, chips = slotted(spec) end
    local out = { '{| class="' .. (spec.class or 'wikitable') .. ' gt-table' .. (cards and ' gt-ncards' or '') ..
        (slots and ' gt-slots' or '') .. (chips and ' gt-has-chips' or '') ..
        ((cards and spec.across) and (' gt-across-' .. string.format('%d', spec.across)) or '') ..
        (spec.subjectClasses and (' ' .. spec.subjectClasses) or '') ..
        (anyLevel and ' gtc-container' or '') .. '"' ..
        (spec.style and (' style="' .. spec.style .. '"') or '') .. (spec.attrs and (' ' .. spec.attrs) or '') }
    -- A caption does not wrap (the site's caption.nowrap): a collapsed table hides
    -- what overflows it, and a wrapped caption pushes its [Expand] below the fold.
    if spec.caption and spec.caption ~= '' then out[#out + 1] = '|+ class="nowrap" | ' .. spec.caption end
    -- Entries side by side (perRow) each repeat the columns' heads.
    local heads = {}
    for _ = 1, spec.perRow or 1 do
        for _, column in ipairs(spec.columns) do
            if column.head then heads[#heads + 1] = column.head end
        end
    end
    if spec.head ~= false then
        if cards then out[#out + 1] = '|- class="gt-headrow"' end
        out[#out + 1] = '!' .. table.concat(heads, '!!')
    end
    local perRow = spec.perRow or 1
    local waiting, count, rowAttr, boxed = {}, 0, nil, false
    -- A row holding a level box is top-aligned: the box keeps to its cell's top
    -- right, and entries side by side keep their names level.
    local function top(attr)
        attr = attr or ''
        for _, quote in ipairs({ '"', "'" }) do
            if attr:find('style=' .. quote, 1, true) then
                return (attr:gsub('style=' .. quote, 'style=' .. quote .. 'vertical-align:top;', 1))
            end
        end
        return attr .. ' style="vertical-align:top"'
    end
    local function flush()
        if count == 0 then return end
        for _ = count + 1, perRow do
            for _ in ipairs(spec.columns) do waiting[#waiting + 1] = '' end
        end
        out[#out + 1] = '|-' .. (boxed and top(rowAttr) or rowAttr or '')
        rowAttr, boxed = nil, false
        -- A space after each bar: a cell opening with + or - would otherwise
        -- read as a caption (|+) or a row break (|-).
        out[#out + 1] = '| ' .. table.concat(waiting, '\n| ')
        waiting, count = {}, 0
    end
    -- A column's label on a card: its cardLabel (for a head that is a picture
    -- or blank), the head over it, or for a column sitting under the one
    -- before it, that head.
    local labels, last = {}, ''
    for _, column in ipairs(spec.columns) do
        if column.head then last = headText(column.head) end
        labels[column.id] = column.cardLabel or last
    end
    for _, row in ipairs(spec.rows) do
        if row.raw then
            flush()
            -- A raw row opening with its own |- line keeps that line's attributes.
            if row.raw:sub(1, 2) == '|-' then
                out[#out + 1] = row.raw
            else
                for _, line in ipairs(rawLines(row.raw, spec.columns, labels)) do out[#out + 1] = line end
            end
        else
            -- A row the editors placed before this one (a heading inside the
            -- table): TableNote|<table>|before <row>|raw=<the row's wikitext>.
            local before = spec.notes and spec.notes.get(spec.name, 'before ' .. tostring(row.key)) or nil
            if before and before.raw and before.raw ~= '' then
                flush()
                out[#out + 1] = '|-'
                out[#out + 1] = before.raw
            end
            local cells, note = noted(spec, row)
            -- The row's own attributes (a highlight): drawn from the data as
            -- row.line, or the editors' TableNote ...|row=style='...'.
            if row.line and row.line ~= '' then rowAttr = row.line end
            if note and note.row and note.row ~= '' then rowAttr = note.row end
            local level = levels[row]
            -- One entry a row marks the row; entries side by side (perRow) share a
            -- row, so each entry's cells carry its mark.
            local shared = (spec.perRow or 1) > 1
            if level and not shared then
                rowAttr = (rowAttr or '') .. ' data-gt-level="' .. level .. '"' ..
                    (row.counter and (' data-gt-counter="' .. row.counter .. '"') or '')
            end
            if level then boxed = true end
            local attrs = row.attrs or {}
            for at, column in ipairs(spec.columns) do
                local cell = cells[column.id]
                -- A cell the one above spans (its attrs a rowspan) is false: none is drawn.
                local spanned = cell == false
                cell = (cell == nil or spanned) and '' or tostring(cell)
                if level and (column.id == title or (not title and at == 1)) then
                    cell = titled(cell, level, row)
                end
                local attr = attrs[column.id] or (column.align and ('align="' .. column.align .. '"'))
                local class = cellClass(column, role, title) .. hook(spec, column.id)
                if slots then class = class .. ' gt-slot-' .. slotOf(column, role, title) end
                if cards and not filled[column.id] then class = class .. ' gt-none' end
                -- A field this row has no value for: no chip in the card look (gt-empty).
                if cards and column.id ~= title and role[column.id] ~= 'image' and plain(cell) == '' then class = class .. ' gt-empty' end
                if class ~= '' and not (attr and attr:find('class=', 1, true)) then
                    attr = 'class="' .. mw.text.trim(class) .. '"' .. (attr and (' ' .. attr) or '')
                end
                if level and shared then attr = (attr and (attr .. ' ') or '') .. 'data-gt-level="' .. level .. '"' end
                if cards and column.id ~= title and role[column.id] ~= 'image' then
                    if plain(cell) == '' then cell = '&mdash;' end
                    -- A value writing its own bold (gt-marked) keeps its own weights.
                    cell = '<span class="gt-cell-label">' .. labels[column.id] .. '</span>' ..
                        '<span class="gt-cell-value' .. (cell:find("'''", 1, true) and ' gt-marked' or '') .. '">' ..
                        cell .. '</span>'
                end
                if not spanned then waiting[#waiting + 1] = (attr and (attr .. ' |') or '') .. cell end
            end
            count = count + 1
            if count == perRow then flush() end
        end
    end
    flush()
    out[#out + 1] = '|}'
    -- The table's {| opens a line of its own, or it is not read as a table.
    return '<div class="gt-scroll">\n' .. table.concat(out, '\n') .. '\n</div>'
end

-- Upgrade cards: a card per row on a narrow screen (picture and name, the
-- fields as chips, then the text), the same markup a two-column list on a
-- wider one. A field with no data has no chip; a group's heading row is a
-- heading across the cards.
local function drawUpgrades(frame, spec, role, title, filled)
    -- Every picture sits in one box of the table's size, so the names beside
    -- them line up: the largest size a picture cell asks for (|40px), rounded
    -- up to 32, 48, 64 or 80 px; 48 where none asks.
    local asked = 0
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            for _, column in ipairs(spec.columns) do
                if role[column.id] == 'image' then
                    for px in tostring(row.cells[column.id] or ''):gmatch('|%s*(%d+)px') do
                        asked = math.max(asked, tonumber(px))
                    end
                end
            end
        end
    end
    local box = 48
    for _, size in ipairs({ 32, 48, 64, 80 }) do
        if asked > 0 and asked <= size then box = size break end
        if asked > 80 then box = 80 end
    end
    -- A list with no name column sizes its first column to the picture.
    -- A table written to fold (mw-collapsible, mw-collapsed to start folded)
    -- folds as cards too: the caption stays, the cards are the folding content.
    local class = ' ' .. (spec.class or '') .. ' '
    local folds = class:find(' mw-collapsible ', 1, true) and
        (' mw-collapsible' .. (class:find(' mw-collapsed ', 1, true) and ' mw-collapsed' or '')) or ''
    local levels = spec.levels or {}
    local out = { '<div class="gt-up gt-pic-' .. box .. (title and '' or ' gt-up-untitled') .. folds ..
        (spec.subjectClasses and (' ' .. spec.subjectClasses) or '') ..
        (spec.wide and ' gt-wide' or '') .. (spec.across and (' gt-across-' .. string.format('%d', spec.across)) or '') ..
        (spec.anyLevel and ' gtc-container' or '') .. '">' }
    if spec.caption and spec.caption ~= '' then
        out[#out + 1] = '<div class="gt-caption">' .. spec.caption .. '</div>'
    end
    -- A column is a foot field when any row's value is big, so a field sits in
    -- one place on every card.
    local foot = {}
    for _, column in ipairs(spec.columns) do
        if column.id ~= title and role[column.id] ~= 'image' and role[column.id] ~= 'long' and filled[column.id] then
            for _, row in ipairs(spec.rows) do
                if not row.raw and not emptyCell(row.cells[column.id]) and bigField(column, row.cells[column.id]) then
                    foot[column.id] = true
                    break
                end
            end
        end
    end
    out[#out + 1] = '<div class="gt-list' .. (folds ~= '' and ' mw-collapsible-content' or '') .. '">'
    for _, row in ipairs(spec.rows) do
        if row.raw then
            out[#out + 1] = '<div class="gt-group">' .. rawText(row.raw) .. '</div>'
        else
            local before = spec.notes and spec.notes.get(spec.name, 'before ' .. tostring(row.key)) or nil
            if before and before.raw and before.raw ~= '' then
                out[#out + 1] = '<div class="gt-group">' .. rawText(before.raw) .. '</div>'
            end
            local cells, note = noted(spec, row, true)
            -- A note= the table has no Notes column for: under the card's text, or its name.
            local hasNoteColumn = false
            for _, column in ipairs(spec.columns) do
                if column.id == 'note' then hasNoteColumn = true end
            end
            local cardNote = (note and not hasNoteColumn and note.note and note.note ~= '')
                and ('<div class="gt-note">' .. note.note .. '</div>') or ''
            local line = row.line or ''
            if note and note.row and note.row ~= '' then line = ' ' .. note.row end
            if levels[row] then
                line = line .. ' data-gt-level="' .. levels[row] .. '"' ..
                    (row.counter and (' data-gt-counter="' .. row.counter .. '"') or '')
            end
            -- A cell's id (an anchor other pages link to) moves to the card.
            for _, attr in pairs(row.attrs or {}) do
                local id = attr:match('id="([^"]*)"')
                if id then line = line .. ' id="' .. id .. '"' end
            end
            if spec.card then
                -- A subject module's own card (card=): the row, its cells drawn by id
                -- with the notes applied, and its level box in; the card's inside out.
                local level = levels[row] and levelBox(levels[row], row, 'card') or ''
                out[#out + 1] = '<div class="gt-item gt-own"' .. line .. '>\n' ..
                    tostring(spec.card(row.data or {}, cells, level) or '') .. '\n</div>'
            else
            local image, body, chips, more, costs = '', '', {}, {}, {}
            local bodyId, imageId
            for _, column in ipairs(spec.columns) do
                local cell = cells[column.id]
                cell = cell == nil and '' or tostring(cell)
                if column.id == title then
                    -- drawn in the head
                elseif role[column.id] == 'image' then
                    if image == '' and cell ~= '' then image, imageId = cell, column.id end
                elseif emptyCell(cell) and foot[column.id] then
                    -- A foot field keeps its line, a dash, so cards list the same lines.
                    costs[#costs + 1] = '<div class="gt-cost' .. hook(spec, column.id) .. '"><span class="gt-label">' ..
                        headText(column.head) ..
                        '</span><span class="gt-value">&mdash;</span></div>'
                elseif emptyCell(cell) then
                    -- no chip for a field with no data
                elseif role[column.id] == 'long' and body == '' then
                    body, bodyId = cell, column.id
                elseif role[column.id] == 'long' then
                    -- A further text column: a labelled line under the text.
                    more[#more + 1] = '<div class="gt-more' .. hook(spec, column.id) .. '"><span class="gt-label">' ..
                        headText(column.head) ..
                        '</span>\n' .. cell .. '\n</div>'
                elseif foot[column.id] then
                    -- A column with no head draws its value alone.
                    local label = headText(column.head)
                    costs[#costs + 1] = '<div class="gt-cost' .. (label == '' and ' gt-unlabelled' or '') ..
                        hook(spec, column.id) .. '">' ..
                        (label ~= '' and ('<span class="gt-label">' .. label .. '</span>') or '') ..
                        '<span class="gt-value">' .. cell .. '</span></div>'
                elseif filled[column.id] then
                    chips[#chips + 1] = '<span class="gt-chip' .. hook(spec, column.id) .. '"><span class="gt-label">' ..
                        headText(column.head) ..
                        '</span><span class="gt-value">' .. cell .. '</span></span>'
                end
            end
            -- With a level box the head is floats: the picture top left, the
            -- box top right, and the name between them, wrapping below the box
            -- when it does not fit beside it (gt-head-level).
            local head = (image ~= '' and ('<span class="gt-pic' .. hook(spec, imageId) .. '">' .. image .. '</span>') or '') ..
                (levels[row] and levelBox(levels[row], row, 'card') or '') ..
                (title and ('<span class="gt-name' .. hook(spec, title) .. '">' .. (cells[title] or '') .. '</span>') or '')
            -- The text and any further text lines in one block: on a wide screen
            -- the block fills one grid cell, and two blocks there overlap.
            local text = ''
            if body ~= '' or #more > 0 then
                text = '<div class="gt-body' .. hook(spec, bodyId) .. '">' .. (body ~= '' and ('\n' .. body .. '\n') or '') ..
                    table.concat(more, '') .. cardNote .. '</div>'
            elseif cardNote ~= '' then
                head = head .. cardNote
            end
            -- A card with no text (gt-bare) is its fields alone, laid out as a grid.
            out[#out + 1] = '<div class="gt-item' .. (text == '' and ' gt-bare' or '') .. '"' .. line .. '>' ..
                (head ~= '' and ('<div class="gt-head' .. (levels[row] and ' gt-head-level' or '') .. '">' ..
                    head .. '</div>') or '') ..
                '<div class="gt-chips">' .. table.concat(chips, '') .. '</div>' .. text ..
                (#costs > 0 and ('<div class="gt-costs">' .. table.concat(costs, '') .. '</div>') or '') .. '</div>'
            end
        end
    end
    out[#out + 1] = '</div></div>'
    return table.concat(out, '\n')
end

--- One table, in the form that suits it (Template:GameTable/styles.css).
--- `spec` holds:
---   caption, class      the table's caption and class
---   style               the table's style (text-align:center)
---   attrs               further attributes on the table's tag, as written
---                       (`data-sortable-options="Purchasable"` for the sortable gadget)
---   form                the form the subject chooses: table, upgrade or numbers;
---                       an article's `|style=` overrides it, and without either
---                       the content chooses (see formOf)
---   title               the id of the column that names a row, where the first
---                       plain column is not it (a long name read as text);
---                       false where no column names a row
---   columns             a list of { id = 'effect', head = 'Effect', align = 'center' }; a
---                       column with no head sits under the one before it (a
---                       head written `colspan="2" | Upgrade`); `role` ('long',
---                       'plain', 'number' or 'image') sets the column's role
---                       where measuring its text before expansion misreads it;
---                       `chip` ('big' or 'small') places an upgrade card's field
---                       at the card's foot or under its name where the rule
---                       (a cost, a material or a list is big) misreads it
---   rows               a list of { key = <row key>, cells = { effect = '...', ... } };
---                       a row's `attrs` maps a column id to that cell's attributes
---                       (`id="Quick_Ref_Access"`), and a row with `raw` is written
---                       as it stands (a group's heading rows)
---   head                false leaves out the heading row (the rows' own `raw` heads)
---   across              3 or 5 draws upgrade cards that many to a row on a wide screen (a
---                       board the game shows three or five across: a talent tab); a narrow
---                       screen keeps the usual grid
---   wide                true draws each card's picture at its own proportions above the
---                       text, capped to the card's width (a banner with a label), not in
---                       the square box
---   perRow              entries drawn side by side in one row (default 1); the
---                       columns (and their heads, repeated) are one entry's
---   level               false draws no level boxes (a row with a per-level fill
---                       gets one, see levelNames); an article's `|level=no` does
---                       the same; a row's `maxLevel` caps its box, and its
---                       `minLevel` (default 0) is the least it takes
---   notes, name         the notes reader and the table's name in it; a note on
---                       row `before <row>` with `raw=` draws that wikitext as a
---                       row of its own before <row>
--- A note's argument named after a column replaces that cell; `note` fills a
--- column whose id is `note`; `row` is written on the row's own |- line.
-- The looks a list can take: cards or table open as that look with the Table /
-- Cards switch; cards only or table only draw that look alone, with no switch.
local VIEWS = { cards = true, table = true, ['cards only'] = true, ['table only'] = true }

function p.draw(frame, spec)
    -- An article's collapsed= on any module's call: any value but no starts the
    -- table folded; no leaves it open.
    local collapsed = frame.args and frame.args.collapsed
    if collapsed and collapsed ~= '' then
        local class = ' ' .. (spec.class or 'wikitable') .. ' '
        if collapsed == 'no' then
            class = class:gsub(' mw%-collapsed ', ' ')
        else
            if not class:find(' mw-collapsible ', 1, true) then class = class .. 'mw-collapsible ' end
            if not class:find(' mw-collapsed ', 1, true) then class = class .. 'mw-collapsed ' end
        end
        spec.class = mw.text.trim(class)
    end
    -- A row an editor's note hides (hide=yes) is left out; its data stays.
    if spec.notes then
        local kept = {}
        for _, row in ipairs(spec.rows) do
            local note = not row.raw and spec.notes.get(spec.name, row.noteKey or row.key) or nil
            if not (note and note.hide and note.hide ~= '') then kept[#kept + 1] = row end
        end
        spec.rows = kept
    end
    if not spec.caption or spec.caption == '' then spec.caption = defaultTitle(frame, spec.name) end
    -- A table that folds is drawn inside a section box, its caption the box's
    -- head (▾/▸): the head stays put as it opens and closes, for a table and
    -- for cards alike. With no caption it folds as the table it is.
    local box
    local folds = ' ' .. (spec.class or '') .. ' '
    if folds:find(' mw-collapsible ', 1, true) and spec.caption and spec.caption ~= '' then
        box = { name = spec.caption, collapsed = folds:find(' mw-collapsed ', 1, true) ~= nil,
            id = 'gt-' .. mw.uri.anchorEncode(mw.text.killMarkers(spec.caption)) }
        folds = folds:gsub(' mw%-collapsible ', ' ')
        folds = folds:gsub(' mw%-collapsed ', ' ')
        spec.class = mw.text.trim(folds)
        spec.caption = ''
    end
    local role, title, filled = roles(spec)
    if spec.title == false then title = nil elseif spec.title then title = spec.title end
    local form = formOf(frame, spec, role, title)
    spec.levels, spec.anyLevel = levelNames(frame, spec)
    local drawn
    -- Every list is one table a reader can show as cards (gt-swap, the GameTableLayout
    -- gadget). The look it opens in: the invoke's layout=, over the layout's view;
    -- without either, the number and upgrade forms start as cards on a narrow screen
    -- and the table form as a table (gt-as-table) at every width. The reader's own
    -- choice in the gadget stands over all of them. layout=cards only or table only
    -- draws that look alone, with no switch.
    local view = frame.args and frame.args.layout and mw.text.trim(frame.args.layout)
    if not VIEWS[view] then view = spec.view end
    if not VIEWS[view] then view = form == 'table' and 'table' or nil end
    local only = view and view:match('^(%a+) only$')
    if only == 'table' then
        drawn = drawTable(frame, spec, role, title, filled, false)
    elseif only == 'cards' then
        drawn = drawTable(frame, spec, role, title, filled, true)
        drawn = (drawn:gsub(' gt%-ncards', ' gt-ncards gt-as-cards', 1))
    else
        drawn = drawTable(frame, spec, role, title, filled, true)
        drawn = (drawn:gsub(' gt%-ncards', ' gt-ncards gt-swap' .. (view and (' gt-as-' .. view) or ''), 1))
    end
    -- A table's box is as wide as the table; cards fill the width.
    if box then
        if (only or view) ~= 'cards' and form ~= 'upgrade' and form ~= 'numbers' then box.class = 'gt-section-fit' end
        drawn = p.sectionStart(box) .. drawn .. p.sectionEnd()
    end
    local out = { frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }), drawn }
    -- The GameCalculator gadget loads only on pages in its category: a table
    -- with a level box, or a cell holding a calculator field (a tier slider).
    local fields = spec.anyLevel
    if not fields then
        for _, row in ipairs(spec.rows) do
            for _, cell in pairs(row.cells or {}) do
                if tostring(cell):find('gtc-field', 1, true) then fields = true break end
            end
            if fields then break end
        end
    end
    if fields then out[#out + 1] = '[[Category:Pages using gadget GameCalculator]]' end
    -- A swappable list loads the GameTableLayout gadget (its Table / Cards switch).
    if drawn:find('gt-swap', 1, true) then out[#out + 1] = '[[Category:Pages with swappable GameTable lists]]' end
    -- Dated rows load the GameTableDates gadget (today's tick).
    if drawn:find('data-gt-from', 1, true) then out[#out + 1] = '[[Category:Pages with dated GameTable rows]]' end
    if spec.notes then
        for _, line in ipairs(spec.notes.problems(spec.name)) do out[#out + 1] = line end
    end
    return frame:preprocess(table.concat(out, '\n'))
end

--- The cells a row template draws (an editors' template that writes one table
--- row: `|-`, then cells separated by `||` or on lines of their own), as a
--- list, so a module can hand them to p.draw. The template stays the source of
--- what it computes. A cell's own attributes (`style="..." | text`) are dropped.
--- A template writing an HTML row (`<tr><td>...</td></tr>`) is read the same way.
function p.templateCells(frame, title, args)
    local text = frame:expandTemplate({ title = title, args = args })
    text = mw.text.trim(text)
    local cells = {}
    if text:sub(1, 3) == '<tr' then
        for content in text:gmatch('<t[dh][^>]*>(.-)</t[dh]>') do cells[#cells + 1] = mw.text.trim(content) end
        return cells
    end
    text = text:gsub('^|%-[^\n]*\n?', '')
    for line in mw.text.gsplit(text, '\n', true) do
        local first = line:sub(1, 1)
        if first == '|' or first == '!' then
            for cell in mw.text.gsplit(line:sub(2), first .. first, true) do
                local content = cell:match('^[^|{%[]*=[^|{%[]*|(.*)$') or cell
                cells[#cells + 1] = mw.text.trim(content)
            end
        elseif #cells > 0 then
            cells[#cells] = cells[#cells] .. '\n' .. line
        end
    end
    return cells
end

--- A game's board of cards, in the board's shape on every screen
--- (Template:GameTable/styles.css). On a wide screen each card holds its full
--- text; on a narrow one each is a numbered tile linking to its line in a key
--- drawn below the board. Each card spans two of the board's half-columns, so a
--- row the game draws half a card across sits half a column over. `spec` holds:
---   id        the board's anchor, unique on the page; key lines are id-1, id-2..
---   caption   the board's title (else Module:GameTable/titles.json's, keyed by id)
---   columns   the board's width in cards
---   compact   true for tiles and a key at every width (a board too wide
---             for its full text on a desktop: the Research Grid)
---   cards     a list of { row = 0.., column = 0.., half = true for a card
---             set half a card to the right, style = the card's own CSS,
---             body = its wikitext, label = the tile's and key line's label
---             in place of its number (the Research Grid's coordinates) },
---             in the game's order, which numbers them
function p.cards(frame, spec)
    local compact = (spec.compact and ' gt-cards-compact' or '') .. (spec.classes and (' ' .. spec.classes) or '')
    local board = {
        '<div class="gt-cards' .. compact .. '" id="' .. spec.id .. '" style="grid-template-columns: repeat(' ..
            tostring(spec.columns * 2) .. ', minmax(0, 1fr))">',
    }
    local key = { '<div class="gt-cards-key' .. compact .. '">' }
    for number, card in ipairs(spec.cards) do
        local anchor = spec.id .. '-' .. tostring(number)
        local start = card.column * 2 + 1 + (card.half and 1 or 0)
        local style = card.style or ''
        board[#board + 1] = '<div class="gt-card" style="grid-row: ' .. tostring(card.row + 1) ..
            '; grid-column: ' .. tostring(start) .. ' / span 2;' .. style .. '">' ..
            '<div class="gt-card-number">[[#' .. anchor .. '|' .. (card.label or tostring(number)) .. ']]</div>' ..
            '<div class="gt-card-text">\n' .. card.body .. '\n</div></div>'
        -- The key's copy of a level group (p.levelGroup) gets its own box: a field
        -- id is drawn once on a page.
        local keyBody = card.body:gsub('data%-gt%-level="lvl', 'data-gt-level="keylvl')
            :gsub('id="gtc%-field%-lvl', 'id="gtc-field-keylvl')
        key[#key + 1] = '<div class="gt-cards-line" id="' .. anchor .. '" style="' .. style .. '">' ..
            '<div class="gt-cards-line-number">[[#' .. spec.id .. '|' .. (card.label or tostring(number)) .. ']]</div>' ..
            '<div>\n' .. keyBody .. '\n</div></div>'
    end
    board[#board + 1] = '</div>'
    key[#key + 1] = '</div>'
    local caption = (spec.caption and spec.caption ~= '') and spec.caption or defaultTitle(frame, spec.id)
    return frame:preprocess(frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        (caption and ('\n<div class="gt-caption">' .. caption .. '</div>') or '') ..
        '\n' .. table.concat(board, '\n') .. '\n' .. table.concat(key, '\n'))
end

--- A page-wide input (the GameCalculator gadget's page field): every table's
--- formulas on the page read it by name. It starts at its least value.
---   name      the field's name, as the formulas read it ('promotion')
---   label     shown before the box
---   min, max  its limits (default 0, none)
---   mapping   in place of a number box, a select: the gadget's mapping as JSON, each group
---             (a world) of option names, each worth its number
function p.pageInput(spec)
    if spec.mapping then
        return "<div class=\"gt-page-input\" style=\"margin:0.5em 0\"><span class=\"gt-level\">'''" .. spec.label ..
            "''' <span class=\"gtc-field\" id=\"gtc-field-" .. spec.name .. '" data-calculator-type="select"' ..
            ' data-calculator-mapping="' .. mw.text.encode(spec.mapping) .. '"></span></span></div>' ..
            '[[Category:Pages using gadget GameCalculator]]'
    end
    if spec.checked then
        -- A box the reader ticks: the formula reads `checked` while it is ticked, 0 while not.
        return "<div class=\"gt-page-input\" style=\"margin:0.5em 0\"><span class=\"gt-level\">" ..
            '<span class="gtc-field" id="gtc-field-' .. spec.name .. '" data-calculator-type="checkbox"' ..
            ' data-calculator-value="' .. string.format('%.15g', spec.checked) .. '"></span> ' .. spec.label ..
            '</span></div>[[Category:Pages using gadget GameCalculator]]'
    end
    local least = string.format('%d', spec.min or 0)
    return "<div class=\"gt-page-input\" style=\"margin:0.5em 0\"><span class=\"gt-level\">'''" .. spec.label ..
        "''' <span class=\"gtc-field\" id=\"gtc-field-" .. spec.name .. '" data-calculator-type="number"' ..
        ' data-calculator-min="' .. least .. '"' ..
        (spec.max and (' data-calculator-max="' .. string.format('%d', spec.max) .. '"') or '') ..
        ' data-calculator-size="4" style="font:inherit;font-weight:bold;color:inherit;background-color:var(--base-1);' ..
        'border:1px solid var(--contrast-3);border-radius:12px;padding:1px 4px 1px 8px;line-height:1.4">' .. least ..
        '</span></span></div>[[Category:Pages using gadget GameCalculator]]'
end

--- A level box with what it drives, for a value drawn outside a table (an item's
--- box): its fills and cost lines compute at the box's level, as a row's do.
---   name      the box's name, lvl<name>
---   maxLevel, minLevel  its limits
---   digits    how many digits the box shows (default: the max level's, else 3)
---   placeholder  what the empty box reads (default 'Lv'): 'Qty' for a quantity
---   body      the text the box drives
function p.levelGroup(spec)
    local name = 'lvl' .. tostring(spec.name):gsub('[^%w_]', '_')
    return '<span data-gt-level="' .. name .. '">' .. levelBox(name, spec) .. ' ' .. spec.body .. '</span>' ..
        '[[Category:Pages using gadget GameCalculator]]'
end

-- Sections: groups of rows drawn as a picker and one collapsible section each
-- (Template:GameTable/styles.css, the gt-section classes). A section's head is
-- its toggle; MediaWiki floats a toggle right, so the styles set it back.

local function sectionId(group, prefix, at)
    if group.id then return group.id end
    if group.name then return mw.uri.anchorEncode(group.name) end
    return (prefix or 'section') .. '_' .. at
end

local function picture(file, size)
    if not file or file == '' then return '' end
    return '[[File:' .. file .. '|x' .. size .. 'px|link=]]'
end

--- One section's opening markup: its head (picture, name, count line, ▾/▸)
--- and the start of its content; p.sectionEnd closes it.
---   id         the section's anchor (default: the name's)
---   name, image, count  what its head shows
---   collapsed  start closed
---   heading    a heading level (2 to 6) to write a real heading above it
---   lead       { label, value }: a line at the top of its content, the two as
---              a chip ('Recipe From' and where the recipe comes from)
function p.sectionStart(spec)
    local id = sectionId(spec, nil, 1)
    local marks = tonumber(spec.heading)
    local heading = marks and (string.rep('=', marks) .. spec.name .. string.rep('=', marks) .. '\n') or ''
    return heading .. '<div class="gt-section mw-collapsible' .. (spec.collapsed and ' mw-collapsed' or '') ..
        (spec.class and (' ' .. spec.class) or '') ..
        '" id="' .. id .. '"><div class="gt-section-head mw-collapsible-toggle">' ..
        (spec.image and spec.image ~= '' and (picture(spec.image, spec.headSize or 32) .. ' ') or '') ..
        '<span>' .. (spec.name or '') .. '</span>' ..
        (spec.count and spec.count ~= '' and ('<small>' .. spec.count .. '</small>') or '') ..
        '</div><div class="mw-collapsible-content">\n' ..
        (spec.lead and ('<div class="gt-section-lead"><span class="gt-chip"><span class="gt-label">' ..
            spec.lead.label .. '</span> <span class="gt-value">' .. spec.lead.value .. '</span></span></div>\n') or '')
end

function p.sectionEnd()
    return '\n</div></div>'
end

--- The picker: a card per section (picture, name, count line), each a link to
--- its section.
---   groups   { { id, name, image, count }, ... }
---   size     the pictures' height in px (default 48)
---   banners  each card its picture alone, as wide as the picker allows, one
---            under another (a world's banner); the name is the link's text
---            for a reader that shows no picture
function p.picker(spec)
    local cards = {}
    for at, group in ipairs(spec.groups) do
        local id = sectionId(group, spec.id, at)
        local name = group.name or id
        if spec.banners and group.image and group.image ~= '' then
            cards[#cards + 1] = '<div class="gt-pick gt-pick-banner">[[File:' .. group.image .. '|link=#' .. id ..
                '|' .. name .. ']]</div>'
        else
            cards[#cards + 1] = '<div class="gt-pick">' ..
                (group.image and group.image ~= '' and ('<div class="gt-pick-icon">[[File:' .. group.image .. '|x' ..
                    (spec.size or 48) .. 'px|link=#' .. id .. '|' .. name .. ']]</div>') or '') ..
                '<div class="gt-pick-text">[[#' .. id .. '|' .. name .. ']]' ..
                (group.count and group.count ~= '' and ('<small>' .. group.count .. '</small>') or '') .. '</div></div>'
        end
    end
    return '<div class="gt-picker' .. (spec.banners and ' gt-picker-banners' or '') .. '">' .. table.concat(cards) .. '</div>'
end

--- Groups of rows as a picker and one collapsible section each.
---   groups     { { id, name, image, count, body }, ... }: body is the
---              section's content (a T.draw table, any wikitext)
---   id         the anchors' prefix for a group with neither id nor name
---   picker     draw the picker (default true)
---   collapsed  start every section closed (default false)
---   size       the picker's pictures' height in px (default 48)
---   heading    a heading level to write above each section (default none)
---   class      a class of the caller's on the block
---   stack      on a phone, each row of a section's table draws its first cell
---              across the section and the rest side by side under it
--- A table in a section fills it, flush to its edges.
function p.sections(frame, spec)
    local out = { frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }),
        '<div class="gt-sections' .. (spec.stack and ' gt-stacked' or '') .. (spec.class and (' ' .. spec.class) or '') .. '">' }
    if spec.picker ~= false then out[#out + 1] = p.picker(spec) end
    for at, group in ipairs(spec.groups) do
        out[#out + 1] = p.sectionStart({ id = sectionId(group, spec.id, at), name = group.name, image = group.image,
            count = group.count, collapsed = spec.collapsed, heading = spec.heading })
            .. (group.body or '') .. p.sectionEnd()
    end
    out[#out + 1] = '</div>'
    return table.concat(out, '\n')
end

-- The category that loads MediaWiki:Gadget-GameTabs.js on a page.
local TABS_CATEGORY = '[[Category:Pages with GameTable tabs]]'

--- Panels under a strip of tabs, one shown at a time (MediaWiki:Gadget-GameTabs.js).
---   tabs  { { name, id, body }, ... }: a tab's id is its anchor, by default
---         its name's ('Totals' is #Totals); body is any wikitext
--- Every panel is in the page under its own name. Without the script the
--- panels read as sections one under another and the strip as links to them;
--- with it, a hidden panel is still reached by the browser's find, a link to
--- its id opens it, and "Show all" stacks the panels again.
local function tabId(tab)
    return tab.id or mw.uri.anchorEncode(tab.name)
end

-- The ids p.tabs has given on this page: a name used again takes the next
-- number (Totals, Totals-2), so each tab's link and panel stay its own.
local tabIdsUsed = {}

local function uniqueTabIds(tabs)
    for _, tab in ipairs(tabs) do
        if not tab.id then
            local base = mw.uri.anchorEncode(tab.name)
            local count = (tabIdsUsed[base] or 0) + 1
            tabIdsUsed[base] = count
            tab.id = count == 1 and base or (base .. '-' .. count)
        end
    end
end

-- The opening of a set of tabs: its styles, its box and the strip of names.
-- p.tabs and {{Tab Box}} both draw it, so the two cannot drift apart.
local function tabStrip(frame, tabs)
    local strip = {}
    for _, tab in ipairs(tabs) do
        strip[#strip + 1] = '<span class="gt-tab" data-gt-tab="' .. tabId(tab) .. '">[[#' .. tabId(tab) .. '|' ..
            tab.name .. ']]</span>'
    end
    return frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        '<div class="gt-tabs"><div class="gt-tab-strip" role="tablist">' .. table.concat(strip) ..
        '<span class="gt-tabs-all" role="button" tabindex="0">Show all</span></div>\n'
end

-- The opening of one panel, under its own name; closed by '</div>'.
local function tabPanel(tab)
    return '<div class="gt-tab-panel" id="' .. tabId(tab) .. '"><div class="gt-tab-name">' .. tab.name .. '</div>\n'
end

function p.tabs(frame, spec)
    uniqueTabIds(spec.tabs)
    local panels = {}
    for _, tab in ipairs(spec.tabs) do
        panels[#panels + 1] = tabPanel(tab) .. (tab.body or '') .. '\n</div>'
    end
    return tabStrip(frame, spec.tabs) .. table.concat(panels, '\n') .. '\n</div>' .. TABS_CATEGORY
end

local function yes(value)
    value = mw.text.trim(tostring(value or '')):lower()
    return value ~= '' and value ~= 'no' and value ~= '0' and value ~= 'false'
end

local given = V.given

--- {{Section Box|name=|image=|count=|collapsed=|id=|heading=|fit=}} opens a
--- section; {{Section Box/End}} closes it. Whatever sits between is its
--- content. The box is as wide as its content; fit=no gives it the page's width.
function p.sectionBox(frame)
    local args = frame:getParent().args
    return frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        p.sectionStart({ id = given(args.id), name = given(args.name) or given(args[1]), image = given(args.image),
            count = given(args.count), collapsed = yes(args.collapsed), heading = given(args.heading),
            class = (given(args.fit) == nil or yes(args.fit)) and 'gt-section-fit' or nil })
end

function p.sectionBoxEnd()
    return p.sectionEnd()
end

--- {{Section Picker|<name>|<name>|...|image1=|count1=|id1=|size=}}: a card per
--- name, each a link to the section of that name (or to idN).
function p.sectionPicker(frame)
    local args = frame:getParent().args
    local groups = {}
    for at, name in ipairs(args) do
        groups[#groups + 1] = { name = mw.text.trim(name), id = given(args['id' .. at]),
            image = given(args['image' .. at]), count = given(args['count' .. at]) }
    end
    return frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        p.picker({ groups = groups, size = tonumber(args.size) })
end

--- {{Tab Box|<name>|<name>|...|id1=|id2=}} opens a set of tabs (p.tabs) and
--- draws its strip; {{Tab Box/Tab|<name>|id=}} starts each tab's panel, in the
--- same order; {{Tab Box/End}} closes the set. Whatever sits between is the
--- panels' content, written as usual (a table keeps its own pipes). A tab's
--- link is its name (#Totals), or idN where the name repeats on the page; its
--- {{Tab Box/Tab}} then takes the same id.
function p.tabBox(frame)
    local args = frame:getParent().args
    local tabs = {}
    for at, name in ipairs(args) do
        tabs[#tabs + 1] = { name = mw.text.trim(name), id = given(args['id' .. at]) }
    end
    -- What sits before the first {{Tab Box/Tab}}: nothing, normally. Each tab
    -- closes the block before it, so this one gives the first a block to close.
    return tabStrip(frame, tabs) .. '<div class="gt-tab-lead">'
end

function p.tabBoxTab(frame)
    local args = frame:getParent().args
    return '</div>' .. tabPanel({ name = mw.text.trim(args[1] or ''), id = given(args.id) })
end

function p.tabBoxEnd()
    return '\n</div></div>' .. TABS_CATEGORY
end

-- Declared tables ------------------------------------------------------------
--
-- A subject declares its tables in the bot's Python, and its data page
-- (Module:<Subject>/data.json) carries them under _tables: each table's
-- caption, options, columns and rows. {{#invoke:GameTable|table|<Subject>|<table>}}
-- draws one through p.draw (or p.cards for a board) with no Lua of the
-- subject's own.
--
-- A column is a part: { kind = 'amount', field = 'max_level', ... }. Its kind
-- is a function in KINDS below, of the same name as the bot's Python class
-- for it; a new kind is one function here and one class there. A part reads
-- row[part.field], and parts nest: a text's fills, the lines under it, a
-- cost's price while no level is typed. An option written { field = 'x' } is
-- read from each row instead of written once.

local KINDS = {}
p.KINDS = KINDS

-- An option as the row gives it: written once, or { field = 'x' } read per row.
-- The row a declared table is drawing, for a part reading its note: the
-- notes, the table's name and the row's key.
local current = {}

-- An argument of a row's note (`note`), of this table's or another's (`table`),
-- keyed by this row's key or a field of it (`key`); nil where the note sets none.
local pageNotes = {}
local function notedValue(spec, row)
    -- Another subject's notes page where the declaration names one.
    local notes = current.notes
    if spec.page then
        local at = spec.page .. '|' .. (spec.template or '')
        pageNotes[at] = pageNotes[at] or p.notes(spec.page, spec.template, spec.template ~= nil)
        notes = pageNotes[at]
    end
    if not notes then return nil end
    -- A row named outright (a note under the table), or by a field of the row.
    local key = spec.row or (spec.key and row[spec.key]) or current.key
    local note = notes.get(spec.table or current.name, key)
    local value = note and note[spec.note]
    if value == nil or value == '' then return nil end
    -- A note that is a template call takes the declaration's further arguments.
    if spec.args then value = value:gsub('}}$', function() return spec.args .. '}}' end) end
    -- Written into a format where the declaration gives one: {} stands for it.
    if spec.format then return (spec.format:gsub('{}', function() return value end)) end
    return value
end

local function option(value, row)
    if type(value) == 'table' and not value.kind then
        if value.field then return row[value.field] end
        if value.note then return notedValue(value, row) end
    end
    return value
end

-- Text on either side of a part, and its bold, italic or small type. A part
-- with nothing to show draws nothing, its words and type included.
local function dressed(part, text, row)
    if text == '' then return '' end
    text = tostring(option(part.before, row) or '') .. text .. tostring(option(part.after, row) or '')
    if part.bold then text = "'''" .. text .. "'''" end
    if part.italic then text = "''" .. text .. "''" end
    if part.small then text = '<small>' .. text .. '</small>' end
    return text
end

--- One part of a cell drawn from a row. `value` stands in for row[part.field]
--- (an entry of a spread or a list); `nested` is true for a part inside another,
--- which draws nothing where it has no value. A column with no value draws its
--- `empty`, or its kind's own (a dash for an amount).
local function drawPart(part, row, value, nested)
    -- A note's argument stands for the value where the note sets it.
    local noted = part.noted and notedValue(part.noted, row)
    if noted ~= nil then value = noted end
    if value == nil and part.field then value = row[part.field] end
    if value == nil then
        if part.empty ~= nil then return part.empty end
        if nested and part.field then return nil end
    end
    local kind = KINDS[part.kind]
    if not kind and not part.draw then
        return '<span class="error">Module:GameTable: no column kind ' .. mw.text.nowiki(tostring(part.kind)) .. '</span>'
    end
    local drawn = kind and kind(value, part, row)
    -- A subject module's own drawing (draw=): the row, the kind's drawing and the value in.
    if part.draw then drawn = part.draw(row, drawn, value) end
    if drawn == nil then return nil end
    local out = dressed(part, drawn, row)
    -- Parts drawn after this one: straight after it (then), or on lines below (under).
    for _, sub in ipairs(part['then'] or {}) do
        local more = drawPart(sub, row, nil, true)
        if more and more ~= '' then out = out .. more end
    end
    -- A line that starts with '{' (a table, a template drawing one) starts a line
    -- of its own: a table opened mid-line is not one.
    for _, sub in ipairs(part.under or {}) do
        local more = drawPart(sub, row, nil, true)
        if more and more ~= '' then out = out .. (more:sub(1, 1) == '{' and '\n' or '<br>') .. more end
    end
    return out
end
p.drawPart = drawPart

-- The shared argument and number helpers, for the modules that load this one.
p.asText, p.given, p.blank, p.figure, p.commas = V.asText, V.given, V.blank, V.figure, V.commas

-- A number to ten significant figures, whole ones exact; with commas between each three digits: 261,725.
local figure, commas = V.figure, V.commas

function KINDS.plain(value) return tostring(value or '') end
function KINDS.name(value) return p.name(value) end
function KINDS.amount(value, part)
    -- Whole: the figure rounded to a whole number first, as a table of counts writes it.
    if part.whole and value ~= nil then return Numbers.formatnumberwithtootip(string.format('%.0f', value)) end
    return p.amount(value)
end
function KINDS.chance(value, part)
    if value == 0 and part.zero then return part.zero end
    return p.chance(value)
end
function KINDS.area(value) return p.area(value) end
function KINDS.note() return '' end

function KINDS.number(value, part)
    if value == nil then return '&mdash;' end
    value = value * (part.scale or 1) + (part.offset or 0)
    if part.format then return string.format(part.format, value) end
    if part.commas then return commas(value) end
    return figure(value)
end

function KINDS.text(value, part, row)
    local text = tostring(value or '')
    if part.without_totals then text = p.withoutTotals(text) end
    local fill = {}
    for mark, sub in pairs(part.fill or {}) do
        -- A fill written once (`#` = '') is the text itself.
        local drawn = type(sub) == 'string' and sub or drawPart(sub, row, nil, true)
        if drawn ~= nil then fill[mark] = part.bold_fills and ("'''" .. drawn .. "'''") or drawn end
    end
    -- Autolink 'before': the game's own words linked before the fills go in,
    -- so a fill is never linked; each fill stands in as a token meanwhile.
    local tokens
    if part.autolink == 'before' then
        tokens = {}
        for mark, drawn in pairs(fill) do
            tokens[#tokens + 1] = drawn
            fill[mark] = '\127' .. #tokens .. '\127'
        end
    end
    local out = p.text(text, fill, part.screen, part.marks)
    if tokens then
        out = require('Module:Autolink').text({ args = { out } })
        out = out:gsub('\127(%d+)\127', function(at) return tokens[tonumber(at)] end)
    elseif part.autolink then
        out = '{{Autolink|1=' .. out .. '}}'
    end
    if part.costs then out = out .. (drawPart(part.costs, row, nil, true) or '') end
    return out
end

-- A colour (a "#rrggbb" code) as a square swatch, or with shape 'fill' as a bar across its cell.
function KINDS.swatch(value, part)
    if not value or not tostring(value):match('^#%x%x%x%x%x%x$') then return '' end
    local size = part.shape == 'fill' and 'display:block;width:100%;height:1.5em;' or
        'display:inline-block;width:2em;height:2em;vertical-align:middle;'
    return '<span class="gt-swatch" style="' .. size .. 'border:1px solid var(--contrast-3);border-radius:4px;' ..
        'background-color:' .. value .. '"></span>'
end

function KINDS.picture(value, part, row)
    if not value or value == '' then return '' end
    -- A picture the wiki may not have yet is drawn only where its file exists.
    if part.if_exists then
        local file = mw.title.makeTitle('File', value)
        if not (file and file.file and file.file.exists) then return '' end
    end
    local link = option(part.link, row)
    local params = option(part.params, row)
    local out = '[[File:' .. value .. (params and ('|' .. params) or '') ..
        (part.size and ('|' .. string.format('%d', part.size) .. 'px') or '') ..
        (link == false and '' or ('|link=' .. tostring(link or ''))) .. ']]'
    if part.name then
        local name = tostring(row[part.name] or '')
        out = out .. (part.sep or ' ') .. (part.name_link and ('[[' .. name .. ']]') or name)
    end
    return out
end

-- A link to the page the value names, or to `to`; a row whose declared `to`
-- is empty draws the value unlinked, as does a missing page where it asks.
-- Whether a page exists, asked once per title.
local pageExists = {}
function KINDS.link(value, part, row)
    if not value or value == '' then return '' end
    local to = option(part.to, row)
    if part.to ~= nil and (to == nil or to == '') then return tostring(value) end
    -- if_exists: a page the wiki has not got is named, not linked.
    if part.if_exists then
        local target = tostring(to or value)
        if pageExists[target] == nil then
            local title = mw.title.new(target)
            pageExists[target] = title ~= nil and title.exists
        end
        if not pageExists[target] then return tostring(value) end
    end
    return '[[' .. (to and (tostring(to) .. '|') or '') .. tostring(value) .. ']]'
end

-- A value with text shown on hover (Template:Tooltip's markup, set on the text's
-- baseline: a chip centres every span in its value), linked where `to` names a page.
function KINDS.tooltip(value, part, row)
    if value == nil or value == '' then return nil end
    local to = option(part.to, row)
    local inner = to and ('[[' .. tostring(to) .. '|' .. tostring(value) .. ']]') or tostring(value)
    return '<span class="simple-tooltip simple-tooltip-inline tooltipstered" ' ..
        'style="border-bottom: 0; vertical-align: baseline;" data-simple-tooltip="' ..
        mw.text.encode(tostring(option(part.hover, row) or '')) .. '">' .. inner .. '</span>'
end

function KINDS.item(value, part, row)
    if not value or value == '' then return '' end
    local quantity = part.quantity and drawPart(part.quantity, row, nil, true)
    return (quantity and (quantity .. 'x ') or '') .. '{{ItemDisplay|' .. tostring(value) .. '}}'
end

-- Fifteen figures by default: seventeen write 1e35 as 9.9999999999999997e+34, which
-- the coins split into 99s.
function KINDS.coins(value, part)
    if value == nil then return '&mdash;' end
    return '{{Coindisplay|' .. string.format((part and part.format) or '%.15g', value) .. '}}'
end

function KINDS.bits(value)
    if value == nil then return '&mdash;' end
    return '{{Bitsdisplay|' .. string.format('%.17g', value) .. '}}'
end

-- The currencies a price is paid in, where not as an amount alone: a template,
-- or the amount followed by the currency's picture.
local CURRENCIES = {
    Bits = KINDS.bits,
    Coins = KINDS.coins,
    Treasure = { file = 'Sailing Treasure 0.png', link = 'Sailing' },
    Atoms = { file = 'Atoms.png', link = 'Construction#Atom_Collider-0' },
}

function KINDS.price(value, part, row)
    local currency = CURRENCIES[option(part.currency, row) or '']
    if type(currency) == 'function' then return currency(value) end
    if currency then
        return p.amount(value) .. ' [[File:' .. currency.file .. '|32px|link=' .. currency.link .. ']]'
    end
    return p.amount(value)
end

function KINDS.template(_, part, row)
    -- A note's argument stands for the template's text where the note sets it.
    local noted = part.noted and notedValue(part.noted, row)
    if noted then return tostring(noted) end
    local function filled(text)
        return (tostring(text):gsub('{([%w_]+)}', function(name) return tostring(row[name] or '') end))
    end
    local out = { '{{' .. part.template }
    for _, arg in ipairs(part.args or {}) do out[#out + 1] = filled(arg) end
    local names = {}
    for name in pairs(part.named or {}) do names[#names + 1] = name end
    table.sort(names)
    for _, name in ipairs(names) do out[#out + 1] = name .. '=' .. filled(part.named[name]) end
    return table.concat(out, '|') .. '}}'
end

-- `format` is how the gadget writes the fill once a level is typed ('bits': as the game writes bits).
function KINDS.perLevel(value, part)
    if value == nil then return nil end
    local PerLevel = require('Module:PerLevel')
    local out
    if type(value) == 'number' then
        out = PerLevel.text({ kind = 'add', per = value * (part.scale or 1) }, part.form)
    else
        out = PerLevel.text(value, part.form)
    end
    if part.format then
        out = out:gsub('^<span ', '<span data-calculator-format="' .. part.format .. '" ', 1)
    end
    return out
end

-- A GameCalculator field (MediaWiki:Gadget-GameCalculator.js): `attrs` its
-- data-calculator-* attributes, `shown` what it holds before the gadget runs,
-- `label` its name for a screen reader.
local function calculatorField(id, attrs, shown, label)
    local out = { '<span class="gtc-field" id="gtc-field-' .. id .. '"' }
    if label then out[#out + 1] = ' aria-label="' .. label .. '"' end
    for _, pair in ipairs(attrs) do
        out[#out + 1] = ' data-calculator-' .. pair[1] .. '="' .. mw.text.encode(pair[2]) .. '"'
    end
    return table.concat(out) .. '>' .. shown .. '</span>'
end

--- A field the GameCalculator gadget works out from a formula (the bot's, in the gadget's
--- language) reading the page's inputs: { id, formula, format ('game' by default), nan (what
--- it shows where the formula is NaN), shown (before the gadget runs), label }.
function p.formulaField(spec)
    local attrs = { { 'type', 'plain' }, { 'formula', spec.formula }, { 'format', spec.format or 'game' } }
    if spec.nan then attrs[#attrs + 1] = { 'nan-text', spec.nan } end
    return calculatorField(spec.id, attrs, spec.shown or '&ndash;', spec.label)
end

--- A calculator of the page's own inputs: a box for each input ({ name, label, min, max }, or
--- { name, label, checked } for a tick box worth `checked` while ticked), then each output
--- ({ label, formula, format, after, id, words }) worked out from them. `name` keeps its outputs' ids
--- apart from another calculator's on the page; an output's own `id` names it for another output's
--- formula, in any order. With `frame`, the outputs are a table under the boxes: each output, its
--- value and, where the outputs carry `words`, its formula in words.
function p.calculator(spec)
    local parts = { '<div class="gtc-container" style="margin:0.5em 0">' }
    for _, one in ipairs(spec.inputs) do
        parts[#parts + 1] = p.pageInput({ name = one.name, label = one.label, min = one.min, max = one.max,
            checked = one.checked })
    end
    local rows, worded = {}, false
    for at, one in ipairs(spec.outputs) do
        local field = p.formulaField({ id = one.id or ((spec.name or 'calc') .. '_' .. at), formula = one.formula,
            format = one.format }) .. (one.after or '')
        if one.words then worded = true end
        rows[#rows + 1] = { key = one.label, cells = { label = one.label, value = field, words = one.words or '' } }
        if not spec.frame then
            parts[#parts + 1] = '<div><span class="gt-level"><b>' .. one.label .. ':</b> ' .. field .. '</span></div>'
        end
    end
    if spec.frame then
        local columns = { { id = 'label', head = 'Output' }, { id = 'value', head = 'Value' } }
        if worded then columns[#columns + 1] = { id = 'words', head = 'Formula' } end
        parts[#parts + 1] = '\n' .. p.draw(spec.frame, { name = (spec.name or 'calc') .. 'Outputs', rows = rows,
            title = 'label', columns = columns }) .. '\n'
    end
    parts[#parts + 1] = '</div>'
    return table.concat(parts)
end

-- A value as the gadget's game format first writes it: the figure on the
-- game's ladder, with the full figure on hover only from 1,000 up (1.15 K over
-- 1,150). A rounded small value gets no hover, which the gadget would empty.
local function gameShown(value)
    if math.abs(value) >= 1000 then return p.amount(value) end
    return Numbers.formatnumber((string.format('%.10f', value):gsub('0+$', ''):gsub('%.$', '')))
end

-- A slider over the row's tiers (the value, a list), its fields named by
-- `slider`: the tier's `label` beside it, and under it a line for each of
-- `picks` ({label, field}: the field at the tier, as written) and of `amounts`
-- ({label, field, rate field}: the amount at the tier as the game writes it,
-- and its rate in brackets). An amount no tier gives is left out. Before the
-- gadget runs the first tier shows.
function KINDS.tiers(value, part, row)
    local id = tostring(option(part.slider, row))
    local tier = id .. 'tier'
    local tiers = {}
    for _, one in ipairs(value or {}) do tiers[#tiers + 1] = one end
    local function column(field)
        local out = {}
        for at, one in ipairs(tiers) do out[at] = one[field] end
        return out
    end
    local function pick(name)
        local choices = column(name)
        return calculatorField(id .. name, { { 'type', 'plain' }, { 'formula', tier .. '-1' }, { 'format', 'pick' },
            { 'choices', mw.text.jsonEncode(choices) } }, choices[1])
    end
    -- The value at the slider's tier: switch(tier, 1, a, 2, b, ..., last).
    local function game(name)
        local values, parts = column(name), { 'switch(' .. tier }
        for at, one in ipairs(values) do
            if at < #values then parts[#parts + 1] = at end
            parts[#parts + 1] = string.format('%.10g', one)
        end
        return calculatorField(id .. name, { { 'type', 'plain' }, { 'format', 'game' },
            { 'formula', table.concat(parts, ',') .. ')' } }, gameShown(values[1]))
    end
    local function line(label, text)
        return '<div class="gt-cost"><span class="gt-label">' .. label .. '</span><span class="gt-value">' ..
            text .. '</span></div>'
    end
    local lines = {}
    for _, one in ipairs(part.picks or {}) do lines[#lines + 1] = line(one[1], pick(one[2])) end
    for _, one in ipairs(part.amounts or {}) do
        local any = false
        for _, at in ipairs(column(one[2])) do
            if at > 0 then any = true end
        end
        if any then
            lines[#lines + 1] = line(one[1], game(one[2]) .. '&times;' ..
                (one[3] and (' (' .. game(one[3]) .. '&times;/h)') or ''))
        end
    end
    return calculatorField(tier, { { 'type', 'range' }, { 'min', '1' }, { 'max', tostring(#tiers) }, { 'step', '1' } },
        '1', 'Tier') .. ' ' .. pick(part.label) .. '<div class="gt-costs">' .. table.concat(lines) .. '</div>'
end

-- A level box (p.levelGroup) named by the value, its body the parts inside it,
-- computed at the box's level.
function KINDS.level_group(value, part, row)
    local body = {}
    for _, sub in ipairs(part.body or {}) do
        local drawn = drawPart(sub, row, nil, true)
        if drawn and drawn ~= '' then body[#body + 1] = drawn end
    end
    return p.levelGroup({ name = value, maxLevel = option(part.max, row), minLevel = part.least,
        digits = part.digits, body = table.concat(body) })
end

-- A box computing each output at a typed level (p.atLevel), inside a cell: the
-- value its name, label, least level and outputs ({label, formula, format}).
function KINDS.at_level(value, part, row)
    if type(value) ~= 'table' then return nil end
    local outputs = {}
    for _, one in ipairs(value.outputs or {}) do
        outputs[#outputs + 1] = { label = one[1], formula = one[2], format = one[3] }
    end
    return p.atLevel({ name = value.name, label = value.label, min = value.least, outputs = outputs })
end

-- The table being drawn: its data page's values and its at-level box's name,
-- which a formula cell reads.
local drawing = { values = {}, box = nil }

--- A cell the table's at-level box drives (col.formula): the formula with each
--- {name} filled from the row's field of that name, else the table's value, and
--- {box} the box's field. Until a number is typed it shows the row's own value,
--- as an amount. With `times` in place of the formula (a formula of L, the bot's),
--- the cell is the row's value times `times` at the box's number, and the value
--- itself while the box is empty.
function KINDS.formula(value, part, row)
    if value == nil or not drawing.box then return KINDS.amount(value, part) end
    local box = 'at' .. tostring(drawing.box):gsub('[^%w_]', '_')
    local figure = type(value) == 'number' and string.format('%.15g', value) or tostring(value)
    local written = part.times and (figure .. ' * coalesce(atlevel(' .. box .. ', ' ..
        part.times .. '), 1)') or part.formula
    local formula = tostring(written or ''):gsub('{([%w_]+)}', function(name)
        if name == 'box' then return box end
        local given = row[name]
        if given == nil then given = drawing.values[name] end
        if type(given) == 'number' then return string.format('%.15g', given) end
        return given ~= nil and tostring(given) or nil
    end)
    local id = box .. '_' .. tostring(part.id or part.field) .. '_' .. tostring(current.key or ''):gsub('[^%w_]', '_')
    return '<span class="gtc-field" id="gtc-field-' .. id .. '" data-calculator-type="plain" data-calculator-formula="' ..
        attribute(formula) .. '" data-calculator-format="game">' .. KINDS.amount(value, part) .. '</span>'
end

--- A value the gadget works out from the page's inputs: the row's formula (the bot's, in the
--- gadget's language), shown as a dash until the gadget runs.
function KINDS.calc(value, part)
    if type(value) ~= 'string' or value == '' then return nil end
    local id = tostring(part.id or part.field) .. '_' .. tostring(current.key or ''):gsub('[^%w_]', '_')
    return p.formulaField({ id = id, formula = value })
end

function KINDS.costs(_, part, row)
    local today = part.today and drawPart(part.today, row, nil, true) or nil
    local formula = option(part.formula, row)
    if not formula then return today or '' end
    return p.costs({ formula = formula, max = option(part.max, row), format = option(part.format, row),
        unit = option(part.unit, row), today = today, note = option(part.note, row), prefix = part.prefix,
        lines = part.lines, from = option(part.least, row) })
end

-- A value drawn by the kind its row names (a table laid out across its rows).
function KINDS.choose(value, part, row)
    local by = option(part.by, row)
    -- A row naming no kind has nothing here (a mark the game fills from a save).
    if by == nil or by == '' then return nil end
    local chosen = part.kinds and part.kinds[tostring(by)]
    if not chosen then
        return '<span class="error">Module:GameTable: no kind for ' .. mw.text.nowiki(tostring(option(part.by, row))) ..
            '</span>'
    end
    return drawPart(chosen, row, value, true) or ''
end

function KINDS.list(value, part, row)
    local out = {}
    for _, entry in ipairs(value or {}) do
        local isRecord = type(entry) == 'table'
        local drawn = drawPart(part.each, isRecord and entry or {}, (not isRecord) and entry or nil, true)
        if drawn and drawn ~= '' then out[#out + 1] = drawn end
    end
    return table.concat(out, option(part.sep, row) or '<br>')
end

-- The table whose note a column's own part reads under the column's id (true:
-- the table drawn), so a row note's argument is drawn by the part, not pasted in.
local function notedBy(column, id)
    local own = column.noted
    if not own or own.note ~= id or own.page then return nil end
    return own.table or true
end

-- The columns a declaration draws, a spread made one column per head, cut to
-- the ids `wanted` names (all where it names none).
local function declaredColumns(declared, wanted)
    local columns, makers = {}, {}
    for _, column in ipairs(declared.columns) do
        if column.kind == 'spread' then
            -- Known by the field it reads where its id is that field.
            local base = column.id or column.field
            for at, head in ipairs(column.heads) do
                local id = base .. at
                if not wanted or wanted[base] or wanted[id] then
                    columns[#columns + 1] = { id = id, head = head, align = column.align, role = column.role,
                        chip = column.chip, trim = column.trim, cell = column.cell, card = column.card,
                        cardLabel = column.cardLabel }
                    makers[#makers + 1] = { id = id, draw = function(row)
                        local list = row[column.field]
                        local entry = list and list[at]
                        -- An entry beyond the row's list draws nothing; one that is a
                        -- record is drawn as a row of its own.
                        if entry == nil then return '' end
                        if type(entry) == 'table' then return drawPart(column.each, entry) or '' end
                        return drawPart(column.each, row, entry) or ''
                    end }
                end
            end
        else
            -- A column without a heading is known by the field it reads.
            local id = column.id or column.field
            if not wanted or wanted[id] then
                columns[#columns + 1] = { id = id, head = column.head, role = column.role, chip = column.chip,
                    align = column.align, cell = column.cell, trim = column.trim, card = column.card,
                    cardLabel = column.cardLabel, notedBy = notedBy(column, id) }
                makers[#makers + 1] = { id = id, draw = function(row) return drawPart(column, row) or '' end }
            end
        end
    end
    return columns, makers
end

-- The #invoke's options that are not a filter on a field.
local RESERVED = { caption = true, style = true, collapsed = true, columns = true, level = true, id = true,
    class = true, from = true, to = true, also = true, layout = true }

-- Whether a row passes the #invoke's filters: <field>=<value>, by the value as
-- text; and, where the table names a range field, from= and to= by number. A
-- filter the table declares is one even where its name is an option's (class=).
local function kept_row(row, args, range, filters)
    for name, value in pairs(args) do
        if type(name) == 'string' and (not RESERVED[name] or (filters and filters[name])) then
            local held = tostring(row[name])
            -- A declared filter given a list keeps a row holding any listed value.
            if filters and filters[name] and value:find(',', 1, true) then
                local any = false
                for one in mw.text.gsplit(value, ',', true) do
                    if held == mw.text.trim(one) then any = true break end
                end
                if not any then return false end
            elseif held ~= value then
                return false
            end
        end
    end
    if range then
        local at = tonumber(row[range])
        if args.from and args.from ~= '' and (not at or at < tonumber(args.from)) then return false end
        if args.to and args.to ~= '' and (not at or at > tonumber(args.to)) then return false end
    end
    return true
end

-- A group's heading row: its title across every column, then the heads again
-- with the group's own words where it has them.
local function groupHead(group, row, columns)
    local function filled(text)
        return (tostring(text):gsub('{([%w_]+)}', function(name)
            return tostring(name == 'value' and row[group.field] or row[name] or '')
        end))
    end
    -- A run whose heading is empty draws none (the rows before the first heading).
    local title = filled(group.title)
    if title == '' then return nil end
    local raw = '! colspan="' .. #columns .. '"' .. (group.style and (' style="' .. group.style .. '"') or '') ..
        ' | ' .. title
    local heads = {}
    for name in pairs(group.heads or {}) do heads[#heads + 1] = name end
    if #heads == 0 then return raw end
    local cells = {}
    for _, column in ipairs(columns) do
        local own = group.heads[column.id]
        cells[#cells + 1] = own and filled(own) or headText(column.head)
    end
    return raw .. '\n|-\n!' .. table.concat(cells, '!!')
end

-- A board (p.cards) from its declaration: each row a card at its place.
-- A subject's own notes page, read by a table that names none: Data:<Subject> Notes
-- (words spaced: FriendBonuses is Data:Friend Bonuses Notes), TableNote calls.
-- Set by drawNamed for the table it draws.
local defaultNotes

local function drawBoard(frame, name, declared)
    drawing = { values = declared.values or {}, box = declared.atLevel and declared.atLevel.name }
    local cards, widest = {}, 0
    -- The board's notes, where it declares them: a part reads a card's note, and
    -- a note naming no card is reported under the board.
    local declaredNotes = declared.notes or defaultNotes
    local notes = declaredNotes and p.notes(declaredNotes.page,
        declaredNotes.template ~= 'TableNote' and declaredNotes.template or nil) or nil
    if notes then
        for _, row in ipairs(declared.rows) do notes.mark(name, row[declared.key]) end
    end
    for _, row in ipairs(declared.rows) do
        current = { notes = notes, name = name, key = row[declared.key] }
        if kept_row(row, frame.args) then
            -- The level box drives the first `parts` lines (all where it names none).
            local box = declared.levelBox
            local boxed, rest = {}, {}
            for at, part in ipairs(declared.body) do
                local drawn = drawPart(part, row, nil, true)
                if drawn and drawn ~= '' then
                    local into = (box and (not box.parts or at <= box.parts)) and boxed or rest
                    into[#into + 1] = drawn
                end
            end
            local body = table.concat(boxed, '<br>')
            if box then
                body = p.levelGroup({ name = row[box.name], maxLevel = row[box.max], body = body })
            end
            if #rest > 0 then body = body .. (body ~= '' and '<br>' or '') .. table.concat(rest, '<br>') end
            local column = row[declared.column]
            widest = math.max(widest, column + 1)
            cards[#cards + 1] = { row = row[declared.row], column = column, body = body,
                half = declared.half and row[declared.half] or nil,
                label = declared.label and tostring(row[declared.label]) or nil,
                style = declared.style and row[declared.style] or nil }
        end
    end
    current = {}
    local caption = frame.args.caption
    local out = p.cards(frame, { id = frame.args.id or declared.id or name, columns = declared.columns or widest,
        compact = declared.compact, cards = cards, classes = declared.subjectClasses,
        caption = (caption and caption ~= '') and caption or declared.caption })
    -- A box over the board computing each output at a typed level.
    if declared.atLevel then out = withBox(frame, out, declared.atLevel) end
    if notes then
        for _, line in ipairs(notes.problems(name)) do out = out .. '\n' .. line end
    end
    return out
end

-- A declared table's rows, each with the fields its data page publishes once
-- filled back in: those the same on every row (constant), and those the same on
-- every row sharing the table's filter values (shared, by the values as Lua
-- writes them, joined by | after an =, so no key reads as a number). A row's
-- own value comes first.
local function expandedRows(declared)
    local constant, shared = declared.constant, declared.shared
    if not constant and not shared then return declared.rows end
    local out = {}
    for at, raw in ipairs(declared.rows) do
        local group
        if shared then
            local parts = {}
            for i, field in ipairs(shared.by) do parts[i] = tostring(raw[field]) end
            group = shared.values['=' .. table.concat(parts, '|')]
        end
        out[at] = setmetatable({}, { __index = function(_, key)
            local value = raw[key]
            if value == nil and group then value = group[key] end
            if value == nil and constant then value = constant[key] end
            return value
        end })
    end
    return out
end

-- A declared table drawn from the rows the call keeps; `only` keeps those whose
-- field `only.field` holds `only.value` too (one tab or section of the table).
local function drawDeclared(frame, args, name, declared, only)
    drawing = { values = declared.values or {}, box = declared.atLevel and declared.atLevel.name }
    local allRows = expandedRows(declared)
    local function keep(row, filters)
        return kept_row(row, args, declared.range, filters) and (not only or row[only.field] == only.value)
    end
    local wanted
    if args.columns and args.columns ~= '' then
        wanted = {}
        for id in mw.text.gsplit(args.columns, ',', true) do wanted[mw.text.trim(id)] = true end
    end
    local columns, makers = declaredColumns(declared, wanted)
    if wanted then
        local order = {}
        for at, id in ipairs(mw.text.split(args.columns, '%s*,%s*')) do order[id] = at end
        local function place(column) return order[column.id] or order[(column.id:gsub('%d+$', ''))] or 0 end
        table.sort(columns, function(a, b) return place(a) < place(b) end)
    end
    local rows, group = {}, declared.group
    local filters = {}
    for _, name in ipairs(declared.filters or {}) do filters[name] = true end
    -- A filter given a list keeps its rows in the list's order, rows of one value
    -- in the data's.
    local source = allRows
    for field, value in pairs(args) do
        if type(field) == 'string' and filters[field] and value:find(',', 1, true) then
            local place, ordered = {}, {}
            for at, one in ipairs(mw.text.split(value, '%s*,%s*')) do place[one] = place[one] or at end
            for at, row in ipairs(allRows) do ordered[#ordered + 1] = { row = row, at = at } end
            table.sort(ordered, function(a, b)
                local pa = place[tostring(a.row[field])] or math.huge
                local pb = place[tostring(b.row[field])] or math.huge
                if pa ~= pb then return pa < pb end
                return a.at < b.at
            end)
            source = {}
            for at, one in ipairs(ordered) do source[at] = one.row end
            break
        end
    end
    local keys = declared.notes and declared.notes.keys
    -- Counted with ipairs: `#` on a mw.loadJsonData table is 0.
    local keyCount
    if keys then
        keyCount = 0
        for _ in ipairs(keys) do keyCount = keyCount + 1 end
    end
    local declaredNotes = declared.notes or defaultNotes
    local notes = declaredNotes and p.notes(declaredNotes.page,
        declaredNotes.template ~= 'TableNote' and declaredNotes.template or nil, keyCount) or nil
    -- A row's note is named by its key, or by the fields the notes name it by.
    local function noteKey(row)
        if not keys then return row[declared.key] end
        local parts = {}
        for at, field in ipairs(keys) do parts[at] = tostring(row[field] or '') end
        return table.concat(parts, '|')
    end
    -- A note on a row this call leaves out (a filter, a range) names a row of the
    -- table all the same, and is not reported as matching none.
    if notes then
        for _, row in ipairs(allRows) do
            notes.mark(name, noteKey(row))
            notes.mark(name, 'before ' .. tostring(row[declared.key]))
        end
    end
    -- Each row a call of the declared template, its columns the named arguments:
    -- one that draws nothing is left out (but one declaring empty=), and a note's
    -- argument of the same name replaces it. A level box inside a template's box
    -- loses its category, so the gadget's is added once. Rows are joined by
    -- row_sep (a line break by default).
    -- A table that asks to be left out where the call keeps no row draws nothing.
    if declared.skip_empty then
        local any = false
        for _, row in ipairs(source) do
            if keep(row, filters) then any = true break end
        end
        if not any then return '' end
    end
    -- The text form: each row its columns' text, a paragraph each.
    if declared.form == 'text' then
        local lines = {}
        for _, row in ipairs(source) do
            if keep(row, filters) then
                current = { notes = notes, name = name, key = noteKey(row) }
                local text = {}
                for _, column in ipairs(declared.columns) do text[#text + 1] = drawPart(column, row, nil, true) or '' end
                lines[#lines + 1] = table.concat(text)
            end
        end
        current = {}
        return frame:preprocess(table.concat(lines, '\n\n'))
    end
    if declared.template then
        local lines = {}
        for _, row in ipairs(source) do
            if keep(row, filters) then
                current = { notes = notes, name = name, key = noteKey(row) }
                local note = notes and notes.get(name, noteKey(row)) or {}
                local call = { '{{' .. declared.template }
                for _, column in ipairs(declared.columns) do
                    local id = column.id or column.field
                    local value = note[id]
                    if value == nil or value == '' then value = drawPart(column, row, nil, true) end
                    if value and (value ~= '' or column.empty ~= nil) then call[#call + 1] = id .. '=' .. value end
                end
                lines[#lines + 1] = table.concat(call, '|') .. '}}'
            end
        end
        current = {}
        if notes then
            for _, line in ipairs(notes.problems(name)) do lines[#lines + 1] = line end
        end
        local text = table.concat(lines, declared.row_sep or '\n')
        if text:find('data-gt-level', 1, true) then text = text .. '\n[[Category:Pages using gadget GameCalculator]]' end
        return frame:preprocess(text)
    end
    -- Each column's own cell attributes (cell=), on every row, read per row where
    -- the declaration gives a field.
    local cellColumns = {}
    for _, column in ipairs(columns) do
        if column.cell then cellColumns[#cellColumns + 1] = column end
    end
    local function attrsOf(row)
        if #cellColumns == 0 then return nil end
        local attrs = {}
        for _, column in ipairs(cellColumns) do attrs[column.id] = option(column.cell, row) end
        return attrs
    end
    -- A row's own attributes by a field's value; the data's keys are text, and a
    -- number-like one is read back as a number.
    -- Rows written as they stand above the data rows (a heading of two rows).
    for _, raw in ipairs(declared.head_rows or {}) do rows[#rows + 1] = { raw = raw } end
    local highlight = declared.highlight
    local function highlighted(row)
        local value = highlight and row[highlight.field]
        if value == nil then return nil end
        return highlight.styles[value] or highlight.styles[tostring(value)] or highlight.styles[tonumber(value)]
    end
    local last
    for _, row in ipairs(source) do
        if keep(row, filters) then
            if group and row[group.field] ~= last then
                local head = groupHead(group, row, columns)
                if head then rows[#rows + 1] = { raw = head } end
                last = row[group.field]
            end
            current = { notes = notes, name = name, key = noteKey(row) }
            local cells = {}
            for _, maker in ipairs(makers) do cells[maker.id] = maker.draw(row) end
            rows[#rows + 1] = { key = row[declared.key], noteKey = keys and noteKey(row) or nil, cells = cells, data = row,
                attrs = attrsOf(row),
                line = highlighted(row),
                maxLevel = declared.max_level and row[declared.max_level] or nil,
                minLevel = type(declared.min_level) == 'string' and row[declared.min_level] or declared.min_level,
                digits = declared.digits, placeholder = declared.placeholder }
        end
    end
    -- A row under the table's rows, written from a note's argument.
    if declared.last_row then
        current = { notes = notes, name = name }
        local text = notedValue(declared.last_row, {})
        if text then rows[#rows + 1] = { raw = "|colspan='100%'|" .. text } end
    end
    -- A spread's columns that no drawn row fills are left out where it asks (trim).
    local kept = {}
    for _, column in ipairs(columns) do
        local filled = not column.trim
        for _, row in ipairs(rows) do
            if filled then break end
            if row.cells and row.cells[column.id] ~= nil and row.cells[column.id] ~= '' then filled = true end
        end
        if filled then kept[#kept + 1] = column end
    end
    columns = kept
    -- The first row drawn fills a heading's {field}, as it does a caption's.
    local first
    for _, row in ipairs(source) do
        if keep(row, filters) then first = row break end
    end
    for _, column in ipairs(columns) do
        if type(column.head) == 'string' and column.head:find('{', 1, true) then
            column.head = column.head:gsub('{{', '\1'):gsub('}}', '\2')
                :gsub('{([%w_]+)}', function(field) return tostring(first and first[field] or '') end)
                :gsub('\1', '{{'):gsub('\2', '}}')
        end
    end
    local caption = (args.caption and args.caption ~= '') and args.caption or declared.caption
    -- An article's caption is also an anchor where the table says so.
    if declared.caption_anchor and args.caption and args.caption ~= '' then
        caption = '<span id="' .. args.caption .. '">' .. args.caption .. '</span>'
    end
    -- {{PAGENAME}} in a declared caption is the article's title.
    if caption then
        caption = caption:gsub('{{PAGENAME}}', function() return mw.title.getCurrentTitle().text end)
    end
    -- A caption's {field} is filled from the first row drawn.
    if caption and caption:find('{', 1, true) then
        caption = caption:gsub('{([%w_]+)}', function(name) return tostring(first and first[name] or '') end)
    end
    current = {}
    -- collapsed= with any value but no starts the table folded.
    local collapsed = (args.collapsed or '') ~= '' and args.collapsed ~= 'no'
    -- An article's class= stands for the table's classes, and a declared
    -- class_name for those the options give.
    local class = (not filters.class and args.class and args.class ~= '') and args.class or declared.class_name or ('wikitable' ..
        (declared.sortable and ' sortable' or '') ..
        -- Every subject table folds (open unless collapsed); `collapsible = false` opts out.
        ((declared.collapsible ~= false or declared.collapsed or collapsed) and ' mw-collapsible' or '') ..
        ((declared.collapsed or collapsed) and ' mw-collapsed' or '') ..
        (declared.classes and (' ' .. declared.classes) or ''))
    local drawn = p.draw(frame, { name = name, caption = caption, class = class, form = declared.form, title = declared.title, head = declared.head,
        perRow = declared.per_row, across = declared.across, wide = declared.wide, style = declared.style,
        attrs = declared.attrs, level = declared.level, notes = notes, rows = rows, columns = columns,
        card = declared.card, hooks = declared.hooks, subjectClasses = declared.subjectClasses, view = declared.view })
    -- Wikitext around the table: an intro before it, a footer after it in
    -- italics, small, or as its lines stand (a list). A {field} in either is
    -- filled from the first row drawn, and a line whose fields are all empty is
    -- left out.
    local function around(text)
        if not text then return nil end
        local fields, empty = 0, 0
        local filled = text:gsub('{{', '\1'):gsub('}}', '\2'):gsub('{([%w_]+)}', function(field)
            fields = fields + 1
            local value = first and first[field]
            if value == nil or value == '' then empty = empty + 1 return '' end
            return tostring(value)
        end):gsub('\1', '{{'):gsub('\2', '}}')
        if fields > 0 and empty == fields then return nil end
        return filled
    end
    local footer = around(declared.footer)
    if footer then
        local form = declared.footer_form or 'italic'
        footer = form == 'small' and ('<small>' .. footer .. '</small>') or
            (form == 'lines' and footer or ("''" .. footer .. "''"))
        drawn = drawn .. (declared.around_sep or '\n') .. frame:preprocess(footer)
    end
    local intro = around(declared.intro)
    if intro then drawn = frame:preprocess(intro) .. (declared.around_sep or '\n') .. drawn end
    if declared.atLevel then drawn = withBox(frame, drawn, declared.atLevel) end
    if declared.pageInput then
        local input = declared.pageInput
        drawn = p.pageInput({ name = input.name, label = input.label, min = input.least, max = input.most }) .. drawn
    end
    return drawn
end

-- A field's value in a line written once per tab or section: {value} is the
-- value, {field} any field of the first row with it.
local function filledLine(text, row, field, args)
    return (tostring(text):gsub('{(@?[%w_]+)}', function(name)
        local value
        if name:sub(1, 1) == '@' then value = args and args[name:sub(2)] else
            value = name == 'value' and row[field] or row[name] end
        return value == nil and '' or tostring(value)
    end))
end

-- A declared table drawn with a call's options: caption=, style= (table,
-- upgrade or numbers), collapsed=yes, level=no, columns= (column ids,
-- comma-separated: those columns, in that order), and <field>=<value> to keep
-- only the rows whose field holds that value (world=3). A table split by a
-- field (tabs, sections) is one table per value, in the rows' order: tabs in
-- p.tabs, titled; sections each under a heading, with an intro line left out
-- where its fields are empty.
local function drawSplit(frame, args, name, declared)
    -- A board reads its rows with the fields published once filled in.
    if declared.board then
        local board = {}
        for key, value in pairs(declared) do board[key] = value end
        board.rows = expandedRows(declared)
        return drawBoard(frame, name, board)
    end
    local split = declared.tabs or declared.sections
    if not split then return drawDeclared(frame, args, name, declared) end
    local filters = {}
    for _, field in ipairs(declared.filters or {}) do filters[field] = true end
    local firsts, seen, counts = {}, {}, {}
    for _, row in ipairs(expandedRows(declared)) do
        local value = row[split.field]
        if value ~= nil and kept_row(row, args, declared.range, filters) then
            counts[tostring(value)] = (counts[tostring(value)] or 0) + 1
            if not seen[tostring(value)] then
                seen[tostring(value)] = true
                firsts[#firsts + 1] = row
            end
        end
    end
    -- Sections with a picker, or collapsible: each value's table in a section
    -- of p.sections, its head the title, its count line with {n} the rows.
    if declared.sections and (split.picker or split.collapsible) then
        -- A section's head is its table's title: the tables inside take none,
        -- and the call's or the layout's caption stands once over the block.
        local inner = {}
        for key, value in pairs(declared) do inner[key] = value end
        inner.caption, inner.title = false, false
        local innerArgs = {}
        for key, value in pairs(args) do innerArgs[key] = value end
        innerArgs.caption = ''
        local caption = (args.caption and args.caption ~= '') and args.caption or declared.caption
        local groups = {}
        for _, first in ipairs(firsts) do
            local value = first[split.field]
            local function line(text)
                if not text then return nil end
                text = tostring(text):gsub('{n}', tostring(counts[tostring(value)]))
                return filledLine(text, first, split.field, args)
            end
            local body = split.intro and frame:preprocess(line(split.intro)) or ''
            groups[#groups + 1] = { name = line(split.title or '{value}'), id = line(split.anchor),
                image = line(split.image), count = line(split.count),
                body = (body ~= '' and (body .. '\n') or '')
                    .. drawDeclared(frame, innerArgs, name, inner, { field = split.field, value = value }) }
        end
        return (caption and ("'''" .. caption .. "'''\n") or '') ..
            p.sections(frame, { groups = groups, picker = split.picker ~= false, collapsed = split.collapsed,
                size = split.size, stack = split.stack, heading = split.heading and (split.level or 2) or nil })
    end
    local out, tabs = {}, {}
    for _, first in ipairs(firsts) do
        local drawn = drawDeclared(frame, args, name, declared, { field = split.field, value = first[split.field] })
        if declared.tabs then
            tabs[#tabs + 1] = { name = filledLine(split.title or '{value}', first, split.field), body = drawn }
        else
            local lines = {}
            if split.heading then
                local marks = string.rep('=', split.level or 2)
                lines[1] = marks .. filledLine(split.heading, first, split.field, args) .. marks
            end
            if split.intro then
                local fields, empty = 0, 0
                for field in split.intro:gmatch('{([%w_]+)}') do
                    fields = fields + 1
                    local value = field == 'value' and first[split.field] or first[field]
                    if value == nil or value == '' then empty = empty + 1 end
                end
                if fields == 0 or empty < fields then
                    lines[#lines + 1] = frame:preprocess(filledLine(split.intro, first, split.field, args))
                end
            end
            lines[#lines + 1] = drawn
            if split.outro then lines[#lines + 1] = frame:preprocess(filledLine(split.outro, first, split.field, args)) end
            out[#out + 1] = table.concat(lines, '\n')
        end
    end
    if declared.tabs then return p.tabs(frame, { tabs = tabs }) end
    return table.concat(out, split.sep or '\n\n')
end

-- Layout options a subject module writes in snake case, as the data page names them.
local LAYOUT_NAMES = { at_level = 'atLevel', page_input = 'pageInput', level_box = 'levelBox' }

-- A layout with each { value = 'x' } in it replaced by the data page's value x
-- (a formula of the build's numbers, a heading the game writes).
local function withValues(layout, values)
    if type(layout) ~= 'table' then return layout end
    if layout.value ~= nil and layout.kind == nil and next(layout, next(layout)) == nil then
        return values and values[layout.value]
    end
    local out = {}
    for key, value in pairs(layout) do out[key] = withValues(value, values) end
    return out
end

-- A table's declaration: the data page's (its rows, key, filters and fields)
-- with the subject module's layout over it, option by option.
local function withLayout(declared, layout)
    if not layout then return declared end
    local out = {}
    for key, value in pairs(declared) do out[key] = value end
    for key, value in pairs(withValues(layout, declared.values)) do out[LAYOUT_NAMES[key] or key] = value end
    out.hooks = true
    return out
end

-- The fields a layout reads that its data page does not publish, as an error
-- line naming them; nil where every field is published. Read: a part's field,
-- an option written { field = 'x' }, a note's key field, a template's {x}, and
-- the table's own key, filters, tabs, sections, group and highlight fields. A
-- list's or a spread's `each` reads the list's entries, which are not checked.
local function missingFields(subject, name, declared, layout)
    if not (layout and declared.fields) then return nil end
    local published, missing, seen = {}, {}, {}
    for _, field in ipairs(declared.fields) do published[field] = true end
    local function need(field)
        if type(field) == 'string' and field ~= '' and not published[field] and not seen[field] then
            seen[field] = true
            missing[#missing + 1] = field
        end
    end
    local walk
    walk = function(value)
        if type(value) ~= 'table' then return end
        need(value.field)
        if value.note then need(value.key) end
        if value.kind == 'template' then
            for _, text in pairs(value.args or {}) do for field in tostring(text):gmatch('{([%w_]+)}') do need(field) end end
            for _, text in pairs(value.named or {}) do for field in tostring(text):gmatch('{([%w_]+)}') do need(field) end end
        end
        for key, one in pairs(value) do
            if key ~= 'each' and type(one) == 'table' then walk(one) end
        end
    end
    walk(layout.columns)
    walk(layout.body)
    for _, option in ipairs({ 'tabs', 'sections', 'group', 'highlight' }) do walk(layout[option]) end
    if #missing == 0 then return nil end
    table.sort(missing)
    return '<strong class="error">Module:' .. mw.text.nowiki(subject) .. ': the layout of ' .. mw.text.nowiki(name) ..
        ' reads ' .. mw.text.nowiki(table.concat(missing, ', ')) .. ', which Module:' .. mw.text.nowiki(subject) ..
        '/data.json does not publish</strong>'
end

-- A table of a subject, drawn: the data page's declaration with the subject
-- module's layout (`layouts[name]`) over it, then its related tables (after_tables).
-- `settings.styles` names the subject's own stylesheet, loaded after GameTable's.
local function drawNamed(frame, args, subject, name, layouts, settings)
    local data = mw.loadJsonData('Module:' .. subject .. '/data.json')
    local declared = data._tables and data._tables[name]
    if not declared then
        return '<strong class="error">Module:GameTable: Module:' .. mw.text.nowiki(subject) ..
            '/data.json declares no table ' .. mw.text.nowiki(name) .. '</strong>'
    end
    local layout = layouts and layouts[name]
    local problem = missingFields(subject, name, declared, layout)
    declared = withLayout(declared, layout)
    defaultNotes = { page = 'Data:' .. (subject:gsub('(%l)(%u)', '%1 %2')) .. ' Notes' }
    -- A subject module's table carries the subject's and its own class names on
    -- its own element (the table, the card list, the board), for the subject's
    -- stylesheet: gt-<subject> and gt-<subject>-<table>, in lower case, anything
    -- but letters and digits a hyphen.
    if layout then
        local function classed(word) return (mw.ustring.lower(word):gsub('[^%w]+', '-')) end
        local own = 'gt-' .. classed(subject)
        declared.subjectClasses = 'gt-subject ' .. own .. ' ' .. own .. '-' .. classed(name)
    end
    local out = {}
    if problem then out[1] = problem end
    local drawn = drawSplit(frame, args, name, declared)
    if drawn ~= '' then out[#out + 1] = drawn end
    -- Related tables, drawn after this one with the call's own arguments, each
    -- only where it draws something: also= names which (no for none); after_sep
    -- stands between them (a blank line).
    if declared.after_tables then
        local wanted
        if args.also and args.also ~= '' then
            wanted = {}
            for one in mw.text.gsplit(args.also, ',', true) do wanted[mw.text.trim(one)] = true end
        end
        for _, related in ipairs(declared.after_tables) do
            if not wanted or wanted[related] then
                local copied = {}
                for key, value in pairs(args) do copied[key] = value end
                copied.also = nil
                local child = frame:newChild { title = frame:getTitle(), args = copied }
                local more = drawNamed(child, copied, subject, related, layouts, nil)
                if more ~= '' then out[#out + 1] = more end
            end
        end
    end
    local text = table.concat(out, declared.after_sep or '\n\n')
    if settings and settings.styles then
        text = text .. frame:extensionTag('templatestyles', '', { src = settings.styles })
    end
    return text
end

--- {{#invoke:GameTable|table|<Subject>|<table>}}: a table a subject declares
--- on its data page, styled by its subject module's layout where the module
--- gives one (see p.subject). Options as p.subject's tables take them.
function p.table(frame)
    local args = frame.args
    local subject, name = mw.text.trim(args[1] or ''), mw.text.trim(args[2] or '')
    -- The subject module's layouts, where it is one T.subject made.
    local found, module = pcall(require, 'Module:' .. subject)
    local layouts = found and type(module) == 'table' and rawget(module, '_layouts') or nil
    local settings = found and type(module) == 'table' and rawget(module, '_settings') or nil
    return drawNamed(frame, args, subject, name, layouts, settings)
end

--- A subject module: T.subject('Breeding', layouts, settings) is the module
--- Module:Breeding returns. It has a function for every table the subject's
--- data page holds, so an article calls {{#invoke:Breeding|mobs}}; each draws
--- the bot's rows with `layouts[<table>]` (Module:GameTable/doc lists every
--- option), and a function the module sets itself (p.mobs = function(frame)
--- ... end) draws that table instead. `settings.styles` names the subject's
--- stylesheet (Template:Breeding/styles.css), loaded after GameTable's.
function p.subject(subject, layouts, settings)
    layouts, settings = layouts or {}, settings or {}
    local module = { _subject = subject, _layouts = layouts, _settings = settings }
    local data = mw.loadJsonData('Module:' .. subject .. '/data.json')
    local names = {}
    for name in pairs(data._tables or {}) do names[name] = true end
    for name in pairs(layouts) do names[name] = true end
    for name in pairs(names) do
        module[name] = function(frame)
            return drawNamed(frame, frame.args, subject, name, layouts, settings)
        end
    end
    return module
end

--- The values a subject's table publishes once (its data page's `values`: a
--- formula of the build's numbers, a text the game writes), for a subject
--- module to build its layout from. A layout may also name one in place as
--- { value = 'name' }.
function p.values(subject, name)
    local data = mw.loadJsonData('Module:' .. subject .. '/data.json')
    local declared = data._tables and data._tables[name]
    return declared and declared.values or {}
end

--- {{#invoke:GameTable|value|<Subject>|<table>|<path>}}: one value a subject's data page publishes
--- for a table, by a dotted path from the table (values.start.climbs, rows.1.unlock_text), for
--- the figures an article's own sentences name.
function p.value(frame)
    local args = frame.args
    local path = mw.text.trim(args[3] or '')
    local data = mw.loadJsonData('Module:' .. mw.text.trim(args[1] or '') .. '/data.json')
    local held = data._tables and data._tables[mw.text.trim(args[2] or '')]
    for step in mw.text.gsplit(path, '.', true) do
        held = type(held) == 'table' and held[tonumber(step) or step] or nil
    end
    if held == nil or type(held) == 'table' then
        error('GameTable: no value ' .. path, 0)
    end
    return tostring(held)
end

--- The rows of a subject's table a call keeps, for a table a subject module
--- draws itself: every row the data page holds, with the fields it publishes
--- once filled in, kept by the call's filters (`args`, a frame's args) where
--- the table declares them.
function p.rows(subject, name, args)
    local data = mw.loadJsonData('Module:' .. subject .. '/data.json')
    local declared = data._tables and data._tables[name]
    if not declared then return {} end
    local filters = {}
    for _, field in ipairs(declared.filters or {}) do filters[field] = true end
    local out = {}
    for _, row in ipairs(expandedRows(declared)) do
        if not args or kept_row(row, args, declared.range, filters) then out[#out + 1] = row end
    end
    return out
end

return p
