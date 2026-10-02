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
-- p.grid          the Research Grid, square by square as the game lays it out

local data = mw.loadJsonData('Module:Research/data.json')
local T = require('Module:GameTable')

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

-- One grid square as the page draws it: its name, the game's text with each
-- per-level fill in bold, what the text leaves out in small type, its max level.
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

-- The Research Grid laid out as the game lays it out: square n sits in column
-- n % width (A, B, ...) and row n // width. Only the columns and rows holding a
-- named square are drawn. A row is numbered from the grid's bottom row up, as
-- the page has numbered them; an empty square is a dash. `{5 per level}` is the
-- square's level times 5, before the shapes and companions that multiply it.
function p.grid(frame)
    local grid = data.grid
    local by, left, right, top, bottom = {}, math.huge, -1, math.huge, -1
    for _, one in ipairs(grid.squares) do
        by[one.square] = one
        local column, row = one.square % grid.width, math.floor(one.square / grid.width)
        left, right = math.min(left, column), math.max(right, column)
        top, bottom = math.min(top, row), math.max(bottom, row)
    end
    local letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    local head = { '! #s' }
    for column = left, right do
        head[#head + 1] = 'style="min-width:175px;" | ' .. letters:sub(column + 1, column + 1)
    end
    local out = { '{| class="wikitable" style="text-align:center"', table.concat(head, ' !! ') }
    for row = top, bottom do
        out[#out + 1] = '|-'
        out[#out + 1] = "| '''" .. tostring(grid.rows - row) .. "'''"
        for column = left, right do
            local one = by[row * grid.width + column]
            out[#out + 1] = '| ' .. (one and square(one) or '&mdash;')
        end
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

return p