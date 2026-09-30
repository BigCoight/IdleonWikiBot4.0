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
-- the page has numbered them; an empty square is Filler. `{5 per level}` is the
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
            out[#out + 1] = '| ' .. (one and square(one) or "''Filler''")
        end
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

return p
