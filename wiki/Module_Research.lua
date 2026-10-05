-- Draws Research's observations, Posty Notes and shapes from the data
-- IdleonWikiBot publishes.
--
-- The data lives at Module:Research/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Research Notes (see Template:TableNote).
--
-- p.observations  every observation: name, Research level, roll, hint, place found
-- p.postyNotes    every Posty Note: picture, text, level unlocked
-- p.shapes        every shape: picture, name, effect
-- p.grid          the Research Grid as a board, each square at its coordinate
-- p.lenses        every observation lens: picture and name, effect

local data = mw.loadJsonData('Module:Research/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Research Notes')
    return notes
end

function p.observations(frame)
    local rows = {}
    for at, one in ipairs(data.observations) do
        rows[#rows + 1] = { key = one.name, cells = {
            name = '[[File:Research Observation ' .. at .. '.png|40px|link=]] ' .. one.name,
            level = T.amount(one.level), roll = T.amount(one.roll), hint = T.text(one.hint), found = T.area(one.found),
        } }
    end
    return T.draw(frame, { name = 'observations', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = ' Observation ' }, { id = 'level', head = ' Research level required ' },
            { id = 'roll', head = ' Roll required ' }, { id = 'hint', head = ' Location Hint ' },
            { id = 'found', head = ' Location Found' } }, rows = rows })
end

function p.postyNotes(frame)
    local rows = {}
    for _, one in ipairs(data.postyNotes) do
        rows[#rows + 1] = { key = tostring(one.index + 1), cells = {
            image = '[[File:Research Posty Note ' .. (one.index + 1) .. '.png|80px|link=]]',
            description = T.text(one.text), level = one.level and T.amount(one.level) or '',
        } }
    end
    return T.draw(frame, { name = 'postyNotes', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Posty Note ' }, { id = 'description', head = ' Description ' },
            { id = 'level', head = ' Level unlocked' } }, rows = rows })
end

function p.shapes(frame)
    local rows = {}
    for _, one in ipairs(data.shapes) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Research Shape ' .. one.name .. '.png|40px|link=]]',
            name = one.name,
            effect = T.text(one.text, { ['{'] = string.format('%.10g', one.bonus),
                ['}'] = string.format('%.10g', 1 + one.bonus / 100) }),
        } }
    end
    return T.draw(frame, { name = 'shapes', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Image ' }, { id = 'name', head = ' Shape ' },
            { id = 'effect', head = ' Effect' } }, rows = rows })
end

-- A square's marks as the grid screen fills them: `{` its curve, `}` one plus
-- it in hundredths, `|` the level, `$` its own number per level.
local function filled(one)
    local fill = { ['|'] = PerLevel.text({ kind = 'add', per = 1 }) }
    if one.curve then
        fill['{'], fill['}'] = PerLevel.text(one.curve), PerLevel.text(one.curve, 'multi')
    end
    if one.dollar then fill['$'] = PerLevel.text(one.dollar) end
    return (one.text:gsub('[{}|%$]', function(mark) return "'''" .. (fill[mark] or 'X') .. "'''" end))
end

-- One grid square as the page draws it: its name and a level box, the game's
-- text with each per-level fill in bold, what the text leaves out in small
-- type, its max level.
local function square(one)
    local lines = {}
    for line in mw.text.gsplit(filled(one), '@', true) do
        line = mw.text.trim(line)
        if line ~= '' then lines[#lines + 1] = line end
    end
    local out = T.levelGroup({ name = 'grid' .. one.square, maxLevel = one.maxLevel,
        body = "'''" .. one.name .. "''' <br/>''" .. table.concat(lines, '<br>') .. "''" })
    for _, line in ipairs(one.explain or {}) do
        out = out .. '<br/><small>' .. line .. '</small>'
    end
    return out .. "<br/><small>'''Max LV:''' " .. T.amount(one.maxLevel) .. '</small>'
end

-- The Research Grid as a compact board (Module:GameTable's p.cards: tiles and
-- a key at every width, the grid being too wide for full text), laid out as the
-- game lays it out: square n sits in column n % width and row n // width. Only
-- the columns and rows holding a named square are drawn. Each tile is labelled
-- with the game's coordinate, a column letter (A, B, ...) and a row number
-- counted from the grid's bottom row up, as the page has numbered them. `{5
-- per level}` is the square's level times 5, before the shapes and companions
-- that multiply it.
function p.grid(frame)
    local grid = data.grid
    local left, right, top = math.huge, -1, math.huge
    local squares = {}
    for _, one in ipairs(grid.squares) do
        local column, row = one.square % grid.width, math.floor(one.square / grid.width)
        left, right, top = math.min(left, column), math.max(right, column), math.min(top, row)
        squares[#squares + 1] = { one = one, column = column, row = row }
    end
    table.sort(squares, function(a, b) return a.one.square < b.one.square end)
    local letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    local cards = {}
    for _, at in ipairs(squares) do
        cards[#cards + 1] = { row = at.row - top, column = at.column - left, body = square(at.one),
            label = letters:sub(at.column + 1, at.column + 1) .. tostring(grid.rows - at.row) }
    end
    return T.cards(frame, { id = frame.args.id or 'research-grid', columns = right - left + 1, compact = true,
        cards = cards })
end

-- Every observation lens: its picture and name, and what it does; the { is
-- the figure the screen fills it with, where the data gives one.
function p.lenses(frame)
    local rows = {}
    for _, one in ipairs(data.lenses) do
        local fill = one.fill and { ['{'] = string.format('%.10g', one.fill) } or nil
        rows[#rows + 1] = { key = one.name, cells = {
            lens = '[[File:Research Lens ' .. one.name .. '.png|40px]]' .. one.name, effect = T.text(one.text, fill),
        } }
    end
    return T.draw(frame, { name = 'lenses', notes = reader(), rows = rows, columns = {
        { id = 'lens', head = 'Lens' }, { id = 'effect', head = 'Effect' } } })
end

return p
