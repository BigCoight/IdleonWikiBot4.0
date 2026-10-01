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

local p = {}

--- An amount as {{Numdisplay}} draws it: the game's notation, the full figure
--- on hover. `nil` is a dash.
function p.amount(value)
    if value == nil then return '&mdash;' end
    local text = string.format('%.10f', value):gsub('0+$', ''):gsub('%.$', '')
    return Numbers.formatnumberwithtootip(text)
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
--- in it (the game's picture glyphs, 貴貯) is left out.
function p.text(text, fill)
    fill = fill or {}
    -- One pass over the game's text, so a filled mark's own braces are never
    -- read as marks.
    local out = tostring(text or ''):gsub('[{}%$~%^#%]]', function(mark) return fill[mark] or 'X' end)
    local lines = {}
    for line in mw.text.gsplit(out, '@', true) do
        line = mw.text.trim(line)
        if line:find('[%w]') then lines[#lines + 1] = line end
    end
    return (table.concat(lines, '<br>'):gsub('%s+', ' '))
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
        ['{'] = string.format('%.10g', value),
        ['}'] = string.format('%.10g', 1 + value / 100),
        ['#'] = '',
    }
end

--- A map's name as {{Area}} draws it: a link to its place on the Worlds page,
--- with the world map on hover. Nothing for no name.
function p.area(name)
    if not name or name == '' then return '' end
    return '{{Area|' .. name .. '}}'
end

--- `+{% Build Rate` with 10 per level: `+{10 per level}% Build Rate`.
function p.perLevel(value)
    return '{' .. (string.format('%.10g', value)) .. ' per level}'
end

--- A reader of one subject's notes page. `get(table, row)` returns the note's
--- arguments (and records the row as drawn); `problems(table)` returns error
--- lines for unreadable calls and for notes on `table` that matched no row.
function p.notes(page)
    local read = Notes.read(page, 'TableNote')
    local by, used = {}, {}
    for _, one in ipairs(read.notes) do
        local key = (one.args[1] or '') .. '|' .. (one.args[2] or '')
        by[key] = one.args
    end
    local reader = {}
    function reader.get(tableName, row)
        local key = tableName .. '|' .. tostring(row)
        used[key] = true
        return by[key]
    end
    function reader.problems(tableName)
        local out = {}
        for _, problem in ipairs(read.problems) do
            out[#out + 1] = '<span class="error">' .. page .. ', ' .. problem .. '</span>'
        end
        local prefix, stray = tableName .. '|', {}
        for key, _ in pairs(by) do
            if key:sub(1, #prefix) == prefix and not used[key] then stray[#stray + 1] = key end
        end
        table.sort(stray)
        for _, key in ipairs(stray) do
            out[#out + 1] = '<span class="error">' .. page .. ': TableNote ' .. mw.text.nowiki(key) ..
                ' matches no row</span>'
        end
        return out
    end
    return reader
end

--- One table. `spec` holds:
---   caption, class      the table's caption and class
---   style               the table's style (text-align:center)
---   columns             a list of { id = 'effect', head = 'Effect', align = 'center' }; a
---                       column with no head sits under the one before it (a
---                       head written `colspan="2" | Upgrade`)
---   rows                a list of { key = <row key>, cells = { effect = '...', ... } };
---                       a row's `attrs` maps a column id to that cell's attributes
---                       (`id="Quick_Ref_Access"`), and a row with `raw` is written
---                       as it stands (a group's heading rows)
---   head                false leaves out the heading row (the rows' own `raw` heads)
---   perRow              entries drawn side by side in one row (default 1); the
---                       columns (and their heads, repeated) are one entry's
---   notes, name         the notes reader and the table's name in it; a note on
---                       row `before <row>` with `raw=` draws that wikitext as a
---                       row of its own before <row>
--- A note's argument named after a column replaces that cell; `note` fills a
--- column whose id is `note`; `row` is written on the row's own |- line.
function p.draw(frame, spec)
    local out = { '{| class="' .. (spec.class or 'wikitable') .. '"' ..
        (spec.style and (' style="' .. spec.style .. '"') or '') }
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
    if spec.head ~= false then out[#out + 1] = '!' .. table.concat(heads, '!!') end
    local perRow = spec.perRow or 1
    local waiting, count, rowAttr = {}, 0, nil
    local function flush()
        if count == 0 then return end
        for _ = count + 1, perRow do
            for _ in ipairs(spec.columns) do waiting[#waiting + 1] = '' end
        end
        out[#out + 1] = '|-' .. (rowAttr and (rowAttr) or '')
        rowAttr = nil
        -- A space after each bar: a cell opening with + or - would otherwise
        -- read as a caption (|+) or a row break (|-).
        out[#out + 1] = '| ' .. table.concat(waiting, '\n| ')
        waiting, count = {}, 0
    end
    for _, row in ipairs(spec.rows) do
        if row.raw then
            flush()
            -- A raw row opening with its own |- line keeps that line's attributes.
            if row.raw:sub(1, 2) ~= '|-' then out[#out + 1] = '|-' end
            out[#out + 1] = row.raw
        else
            -- A row the editors placed before this one (a heading inside the
            -- table): TableNote|<table>|before <row>|raw=<the row's wikitext>.
            local before = spec.notes and spec.notes.get(spec.name, 'before ' .. tostring(row.key)) or nil
            if before and before.raw and before.raw ~= '' then
                flush()
                out[#out + 1] = '|-'
                out[#out + 1] = before.raw
            end
            local note = spec.notes and spec.notes.get(spec.name, row.key) or nil
            -- The row's own attributes (a highlight): drawn from the data as
            -- row.line, or the editors' TableNote ...|row=style='...'.
            if row.line and row.line ~= '' then rowAttr = row.line end
            if note and note.row and note.row ~= '' then rowAttr = note.row end
            local attrs = row.attrs or {}
            for _, column in ipairs(spec.columns) do
                local cell = row.cells[column.id] or ''
                if note and note[column.id] and note[column.id] ~= '' then cell = note[column.id] end
                local attr = attrs[column.id] or (column.align and ('align="' .. column.align .. '"'))
                waiting[#waiting + 1] = (attr and (attr .. ' |') or '') .. cell
            end
            count = count + 1
            if count == perRow then flush() end
        end
    end
    flush()
    out[#out + 1] = '|}'
    if spec.notes then
        for _, line in ipairs(spec.notes.problems(spec.name)) do out[#out + 1] = line end
    end
    return frame:preprocess(table.concat(out, '\n'))
end

--- A game's board of cards, in the board's shape on every screen
--- (Template:GameTable/styles.css). On a wide screen each card holds its full
--- text; on a narrow one each is a numbered tile linking to its line in a key
--- drawn below the board. Each card spans two of the board's half-columns, so a
--- row the game draws half a card across sits half a column over. `spec` holds:
---   id        the board's anchor, unique on the page; key lines are id-1, id-2..
---   columns   the board's width in cards
---   cards     a list of { row = 0.., column = 0.., half = true for a card
---             set half a card to the right, style = the card's own CSS,
---             body = its wikitext }, in the game's order, which numbers them
function p.cards(frame, spec)
    local board = {
        '<div class="gt-cards" id="' .. spec.id .. '" style="grid-template-columns: repeat(' ..
            tostring(spec.columns * 2) .. ', minmax(0, 1fr))">',
    }
    local key = { '<div class="gt-cards-key">' }
    for number, card in ipairs(spec.cards) do
        local anchor = spec.id .. '-' .. tostring(number)
        local start = card.column * 2 + 1 + (card.half and 1 or 0)
        local style = card.style or ''
        board[#board + 1] = '<div class="gt-card" style="grid-row: ' .. tostring(card.row + 1) ..
            '; grid-column: ' .. tostring(start) .. ' / span 2;' .. style .. '">' ..
            '<div class="gt-card-number">[[#' .. anchor .. '|' .. tostring(number) .. ']]</div>' ..
            '<div class="gt-card-text">\n' .. card.body .. '\n</div></div>'
        key[#key + 1] = '<div class="gt-cards-line" id="' .. anchor .. '" style="' .. style .. '">' ..
            '<div class="gt-cards-line-number">[[#' .. spec.id .. '|' .. tostring(number) .. ']]</div>' ..
            '<div>\n' .. card.body .. '\n</div></div>'
    end
    board[#board + 1] = '</div>'
    key[#key + 1] = '</div>'
    return frame:preprocess(frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        '\n' .. table.concat(board, '\n') .. '\n' .. table.concat(key, '\n'))
end

return p