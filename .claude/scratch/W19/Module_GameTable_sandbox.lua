-- Candidate looks for the tables Module:GameTable draws (W19). A sandbox: the
-- maintainer picks a look per kind of layout, and the chosen one moves into
-- Module:GameTable. Nothing outside the sandbox pages calls this module.
--
-- p.preview  redraws one subject's table in a candidate look, from the rows the
--            subject hands Module:GameTable:
--            {{#invoke:GameTable/sandbox|preview|module=Tesseract|fn=upgrades|style=U2}}
--            style: T1 refined table, T2 compact table, T3 card per row on a
--            phone, T4 card per row with label and value lines, U2 card per row, U3 two-column list; A/B draws A on a phone
--            and B on a wider screen.
-- p.board    the Research Grid as a board: style B1 numbered tiles, B2 named
--            tiles, B3 coordinate tiles; A/B as above.
--
-- The CSS is the page's own TemplateStyles sheet, named by `styles=`.

local T = require('Module:GameTable')

local p = {}

-- The text a cell shows, without links, files, tags or templates.
local function plain(cell)
    local s = tostring(cell or '')
    s = s:gsub('&mdash;', '—')
    s = s:gsub('%[%[File:[^%]]*%]%]', ''):gsub('%[%[[^|%]]*|([^%]]*)%]%]', '%1'):gsub('%[%[([^%]]*)%]%]', '%1')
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

-- Each column's role, read from the rows: image (pictures only), long (running
-- text), number, or plain. `title` is the first column that is not a picture.
local function roles(spec, cellsOf)
    local out, title = {}, nil
    for _, column in ipairs(spec.columns) do
        local images, numbers, filled, length = true, true, 0, 0
        for at, row in ipairs(spec.rows) do
            if at > 12 then break end
            if not row.raw then
                local cell = cellsOf(row)[column.id]
                if cell and cell ~= '' then
                    filled = filled + 1
                    images = images and isImage(cell)
                    numbers = numbers and isNumber(cell)
                    length = length + #plain(cell)
                end
            end
        end
        local role = 'plain'
        if filled > 0 and images then role = 'image'
        elseif filled > 0 and length / filled > 30 then role = 'long'
        elseif filled > 0 and numbers then role = 'number' end
        out[column.id] = role
        if not title and role ~= 'image' then title = column.id end
    end
    return out, title
end

-- A row's cells with the editors' notes applied, as Module:GameTable draws them.
local function reader(spec)
    return function(row)
        local note = spec.notes and spec.notes.get(spec.name, row.key) or nil
        if not note then return row.cells end
        local cells = {}
        for _, column in ipairs(spec.columns) do
            local cell = row.cells[column.id]
            if note[column.id] and note[column.id] ~= '' then cell = note[column.id] end
            cells[column.id] = cell
        end
        return cells
    end
end

local function table_(frame, spec, class)
    local cellsOf = reader(spec)
    local role, title = roles(spec, cellsOf)
    local columns, rows = {}, {}
    for _, column in ipairs(spec.columns) do
        columns[#columns + 1] = { id = column.id, align = column.align,
            head = role[column.id] == 'image' and '' or column.head }
    end
    for _, row in ipairs(spec.rows) do
        if row.raw then
            rows[#rows + 1] = row
        else
            local attrs = {}
            for _, column in ipairs(spec.columns) do
                local classes = {}
                if column.id == title then classes[#classes + 1] = 'gtl-sticky' end
                if role[column.id] == 'number' then classes[#classes + 1] = 'gtl-num' end
                if role[column.id] == 'image' then classes[#classes + 1] = 'gtl-img' end
                if role[column.id] == 'long' then classes[#classes + 1] = 'gtl-long' end
                if #classes > 0 then attrs[column.id] = 'class="' .. table.concat(classes, ' ') .. '"' end
            end
            rows[#rows + 1] = { key = row.key, cells = cellsOf(row), attrs = attrs, line = row.line }
        end
    end
    local drawn = T.draw(frame, { caption = spec.caption, class = 'wikitable ' .. class, style = spec.style,
        columns = columns, rows = rows, head = spec.head, perRow = spec.perRow })
    -- The table's {| opens a line of its own, or it is not read as a table.
    return '<div class="gtl-scroll">\n' .. drawn .. '\n</div>'
end

-- One card or list line per row. `kind` is 'cards' (U2: fields as chips),
-- 'pairs' (T3: fields as label and value lines) or 'list' (U3).
-- A field with no data: empty, or only a dash. A chip or list field is not
-- drawn for it; a card's label and value lines (T3, T4) keep it as a dash.
local function blank(cell)
    local s = plain(cell)
    return s == '' or s == '—'
end

local function entries(frame, spec, kind)
    local cellsOf = reader(spec)
    local role, title = roles(spec, cellsOf)
    local out = { '<div class="gtl-' .. kind .. '">' }
    if spec.caption and spec.caption ~= '' then
        out[#out + 1] = '<div class="gtl-caption">' .. spec.caption .. '</div>'
    end
    -- A column with a value in any row is a field on every card, an empty
    -- cell drawn as a dash, so every card lists the same fields.
    local filled = {}
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local cells = cellsOf(row)
            for _, column in ipairs(spec.columns) do
                if plain(cells[column.id]) ~= '' then filled[column.id] = true end
            end
        end
    end
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local cells = cellsOf(row)
            local image, body, fields = '', '', {}
            for _, column in ipairs(spec.columns) do
                local cell = cells[column.id] or ''
                if column.id == title then
                    -- drawn in the head
                elseif role[column.id] == 'image' then
                    if image == '' and cell ~= '' then image = cell end
                elseif role[column.id] == 'long' and body == '' then
                    if plain(cell) ~= '' then body = cell end
                elseif filled[column.id] then
                    fields[#fields + 1] = { head = column.head or '', cell = plain(cell) ~= '' and cell or '&mdash;' }
                end
            end
            local name = '<span class="gtl-name">' .. (cells[title] or '') .. '</span>'
            local head = '<div class="gtl-head">' ..
                (image ~= '' and ('<span class="gtl-pic">' .. image .. '</span>') or '') .. name .. '</div>'
            local parts = {}
            if kind == 'list' then
                for _, field in ipairs(fields) do
                    if not blank(field.cell) then
                        parts[#parts + 1] = '<span class="gtl-meta-item"><span class="gtl-label">' .. field.head ..
                            '</span> <span class="gtl-value">' .. field.cell .. '</span></span>'
                    end
                end
                out[#out + 1] = '<div class="gtl-list-row">' .. head .. '<div class="gtl-list-main">' ..
                    (body ~= '' and ('<div class="gtl-body">\n' .. body .. '\n</div>') or '') ..
                    '<div class="gtl-meta">' .. table.concat(parts, '') .. '</div></div></div>'
            else
                for _, field in ipairs(fields) do
                    if kind == 'cards' then
                        if not blank(field.cell) then
                            parts[#parts + 1] = '<span class="gtl-chip"><span class="gtl-label">' .. field.head ..
                                '</span><span class="gtl-value">' .. field.cell .. '</span></span>'
                        end
                    else
                        parts[#parts + 1] = '<div class="gtl-pair"><span class="gtl-label">' .. field.head ..
                            '</span><span class="gtl-value">' .. field.cell .. '</span></div>'
                    end
                end
                local text = body ~= '' and ('<div class="gtl-body">\n' .. body .. '\n</div>') or ''
                local block = '<div class="gtl-' .. (kind == 'cards' and 'chips' or 'fields') .. '">' ..
                    table.concat(parts, '') .. '</div>'
                -- U2 draws its chips above the effect text, so the chips line up
                -- across a row and the text that varies comes last.
                out[#out + 1] = '<div class="gtl-card">' .. head ..
                    (kind == 'cards' and (block .. text) or (text .. block)) .. '</div>'
            end
        end
    end
    out[#out + 1] = '</div>'
    return frame:preprocess(table.concat(out, '\n'))
end

local LOOKS = {
    T1 = function(frame, spec) return table_(frame, spec, 'gtl-t1') end,
    T2 = function(frame, spec) return table_(frame, spec, 'gtl-t2') end,
    T3 = function(frame, spec)
        return '<div class="gtl-phone">' .. entries(frame, spec, 'pairs') .. '</div>' ..
            '<div class="gtl-wide">' .. table_(frame, spec, 'gtl-t1') .. '</div>'
    end,
    T4 = function(frame, spec) return entries(frame, spec, 'pairs') end,
    U2 = function(frame, spec) return entries(frame, spec, 'cards') end,
    U3 = function(frame, spec) return entries(frame, spec, 'list') end,
}

-- `A` or `A/B`: A on a phone, B on a wider screen.
local function look(style, frame, spec)
    local phone, wide = style:match('^(%w+)/(%w+)$')
    if not phone then return LOOKS[style](frame, spec) end
    return '<div class="gtl-phone">' .. LOOKS[phone](frame, spec) .. '</div>' ..
        '<div class="gtl-wide">' .. LOOKS[wide](frame, spec) .. '</div>'
end

local function styles(frame)
    local src = frame.args.styles
    if not src or src == '' then return '' end
    return frame:extensionTag('templatestyles', '', { src = src })
end

function p.preview(frame)
    local args = frame.args
    local style = args.style or 'T1'
    for name in style:gmatch('%w+') do
        if not LOOKS[name] then return '<span class="error">GameTable/sandbox: no look ' .. name .. '</span>' end
    end
    local shim = setmetatable({ draw = function(f, spec) return look(style, f, spec) end }, { __index = T })
    local subjectName = 'Module:' .. args.module
    package.loaded['Module:GameTable'] = shim
    package.loaded[subjectName] = nil
    local ok, subject = pcall(require, subjectName)
    local out
    if ok then
        local child = frame:newChild({ title = subjectName, args = { caption = args.caption } })
        ok, out = pcall(subject[args.fn], child)
    else
        out = subject
    end
    package.loaded['Module:GameTable'] = T
    package.loaded[subjectName] = nil
    if not ok then return '<span class="error">GameTable/sandbox: ' .. tostring(out) .. '</span>' end
    return styles(frame) .. out
end

-- One Research Grid square as Module:Research draws it.
local function square(one)
    local lines = {}
    for line in mw.text.gsplit(one.text, '@', true) do
        line = mw.text.trim(line)
        if line ~= '' then lines[#lines + 1] = line end
    end
    local text = table.concat(lines, '<br>'):gsub('(%b{})', "'''%1'''")
    local out = "'''" .. one.name .. "''' <br/>''" .. text .. "''"
    for _, line in ipairs(one.explain or {}) do
        out = out .. '<br/><small>' .. line .. '</small>'
    end
    return out .. "<br/><small>'''Max LV:''' " .. T.amount(one.maxLevel) .. '</small>'
end

-- The board: tiles in the grid's shape, a key below. `tile` labels a tile,
-- `line` labels its key line; `named` shows names on the board and the key at
-- every width (B2).
local function board(frame, squares, id, letters, tile, line, named)
    local out = { '<div class="gtl-board' .. (named and ' gtl-board-named' or '') .. '" id="' .. id ..
        '" style="grid-template-columns: repeat(' .. tostring(#letters * 2) .. ', minmax(0, 1fr))">' }
    local key = { '<div class="gtl-key">' }
    for number, one in ipairs(squares) do
        local anchor = id .. '-' .. tostring(number)
        out[#out + 1] = '<div class="gtl-tile" style="grid-row: ' .. tostring(one.row) .. '; grid-column: ' ..
            tostring(one.column * 2 - 1) .. ' / span 2">' ..
            '<div class="gtl-tile-label">[[#' .. anchor .. '|' .. tile(one, number) .. ']]</div>' ..
            '<div class="gtl-tile-text">\n' .. square(one.square) .. '\n</div></div>'
        key[#key + 1] = '<div class="gtl-key-line" id="' .. anchor .. '"><div class="gtl-key-label">[[#' .. id ..
            '|' .. line(one, number) .. ']]</div><div>\n' .. square(one.square) .. '\n</div></div>'
    end
    out[#out + 1] = '</div>'
    key[#key + 1] = '</div>'
    return table.concat(out, '\n') .. '\n' .. table.concat(key, '\n')
end

function p.board(frame)
    local grid = mw.loadJsonData('Module:Research/data.json').grid
    local left, right, top, bottom = math.huge, -1, math.huge, -1
    local list = {}
    for _, one in ipairs(grid.squares) do
        local column, row = one.square % grid.width, math.floor(one.square / grid.width)
        left, right = math.min(left, column), math.max(right, column)
        top, bottom = math.min(top, row), math.max(bottom, row)
        list[#list + 1] = { square = one, index = one.square, column = column, row = row }
    end
    table.sort(list, function(a, b) return a.index < b.index end)
    local all = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    local letters = {}
    for column = left, right do letters[#letters + 1] = all:sub(column + 1, column + 1) end
    for _, one in ipairs(list) do
        one.coordinate = all:sub(one.column + 1, one.column + 1) .. tostring(grid.rows - one.row)
        one.column, one.row = one.column - left + 1, one.row - top + 1
    end
    local number = function(_, n) return tostring(n) end
    local coordinate = function(one) return one.coordinate end
    local name = function(one) return one.square.name end
    local base = 'gtl-' .. (frame.args.id or 'grid')
    local drawn = {
        B1 = function(id) return board(frame, list, id, letters, number, number, false) end,
        B2 = function(id) return board(frame, list, id, letters, name, number, true) end,
        B3 = function(id) return board(frame, list, id, letters, coordinate, coordinate, false) end,
    }
    local style = frame.args.style or 'B1'
    local phone, wide = style:match('^(%w+)/(%w+)$')
    local out
    if phone then
        out = '<div class="gtl-phone">' .. drawn[phone](base .. '-p') .. '</div>' ..
            '<div class="gtl-wide">' .. drawn[wide](base .. '-w') .. '</div>'
    else
        out = drawn[style](base)
    end
    return styles(frame) .. frame:preprocess(out)
end

return p