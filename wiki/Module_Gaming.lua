-- Draws Gaming's Superbits and Palette from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Gaming/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.superbits  one page of Superbits as the screen lays it out (page=0, 1, 2)
-- p.palette    the Palette board, colour by colour as the screen lays it out

local data = mw.loadJsonData('Module:Gaming/data.json')
local T = require('Module:GameTable')

local p = {}

-- A name with each word capitalised; the game writes some in lower case.
local function title(name)
    return (name:gsub("(%w)([%w']*)", function(first, rest) return first:upper() .. rest end))
end

-- The game's text: its glyph for Bits written out, its @ a line break, and each
-- per-level fill in bold.
local function said(text)
    local out = text:gsub('₣', ' Bits'):gsub('%s*@%s*', '<br>'):gsub('%s+', ' ')
    return (mw.text.trim(out):gsub('(%b{})', "'''%1'''"))
end

-- A cost in full, as {{Bitsdisplay}} takes it: no exponent notation.
local function cost(value)
    return '{{Bitsdisplay|' .. string.format('%.0f', value) .. '}}'
end

-- One page of Superbits: rows of upgrades, each a name and bonus beside its cost.
function p.superbits(frame)
    local page = tonumber(frame.args.page) or 0
    local grid, rows, columns = {}, 0, 0
    for _, one in ipairs(data.superbits) do
        if one.page == page then
            grid[one.row * 100 + one.column] = one
            rows, columns = math.max(rows, one.row + 1), math.max(columns, one.column + 1)
        end
    end
    local heads = {}
    for _ = 1, columns do heads[#heads + 1] = 'Name & Bonus!!Cost' end
    local out = { '{|class="wikitable" style=\'text-align:center\'', '|+', '!' .. table.concat(heads, '!!') }
    for row = 0, rows - 1 do
        out[#out + 1] = '|-'
        local cells = {}
        for column = 0, columns - 1 do
            local one = grid[row * 100 + column]
            local lead = column > 0 and 'style="border-left: 1px solid var(--accent-3)"|' or ''
            if one then
                cells[#cells + 1] = lead .. "'''" .. title(one.name) .. "''' ''<br/>" .. said(one.text) ..
                    "''||" .. cost(one.cost)
            else
                -- An empty slot still holds a space: an attribute followed directly by
                -- the next cell's || is read as the cell's text.
                cells[#cells + 1] = lead .. '&nbsp;||&nbsp;'
            end
        end
        out[#out + 1] = '|' .. table.concat(cells, '||')
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

-- The Palette board: each colour its own colour, its bonus per level, and its
-- chances before Palette Luck. A row the game draws half a colour to the right
-- starts and ends with half a colour's width of space.
function p.palette(frame)
    local rows, last = {}, 0
    for _, one in ipairs(data.palette) do
        rows[one.row] = rows[one.row] or {}
        table.insert(rows[one.row], one)
        last = math.max(last, one.row)
    end
    local pad = '| style="border:none; background:transparent; width:6.25%;" |'
    local out = {
        '{| class="wikitable mw-collapsible" style="text-align:center; width:100%; table-layout:fixed; ' ..
            'border-collapse: separate; border-spacing: 1px;"',
        '|+ The Palette', '|-', '! colspan="16" style="display:none;" |',
    }
    for row = 0, last do
        out[#out + 1] = '|-'
        local list = rows[row] or {}
        table.sort(list, function(a, b) return a.column < b.column end)
        local shifted = list[1] and list[1].shifted
        if not shifted then out[#out + 1] = pad end
        for _, one in ipairs(list) do
            out[#out + 1] = '| colspan="2" style="background-color: rgba(' .. table.concat({
                    one.rgb[1], one.rgb[2], one.rgb[3] }, ', ') .. ', 0.5)"|' ..
                "'''" .. one.name .. "'''<br>''" .. said(one.text) .. "''<br><small>" ..
                "'''Unlock Chance:''' " .. T.chance(one.unlock) ..
                "<br>'''Lvl Up Chance:''' " .. T.chance(one.levelUp) ..
                "<br>'''Lvl Up Chance Scale:''' " .. T.amount(one.levelUpScale) .. 'x per level</small>'
        end
        if not shifted then out[#out + 1] = pad end
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

-- One page of Superbits as cards: the screen's rows of 6 on a wide screen, two
-- to a row on a narrow one, each labelled with its place there.
function p.superbitCards(frame)
    local page = tonumber(frame.args.page) or 0
    local cards, columns = {}, 0
    for _, one in ipairs(data.superbits) do
        if one.page == page then
            columns = math.max(columns, one.column + 1)
            cards[#cards + 1] = { row = one.row, column = one.column,
                place = 'Row ' .. tostring(one.row + 1) .. ' · ' .. tostring(one.column + 1),
                body = "'''" .. title(one.name) .. "'''<br>''" .. said(one.text) .. "''<br>" .. cost(one.cost) }
        end
    end
    return T.cards(frame, { columns = columns, cards = cards })
end

-- The Palette as cards: the board's alternating rows of 7 and 8 on a wide
-- screen (a row of 7 sits half a colour over), two to a row on a narrow one.
function p.paletteCards(frame)
    local cards, columns = {}, 0
    for _, one in ipairs(data.palette) do
        columns = math.max(columns, one.column + 1)
        cards[#cards + 1] = { row = one.row, column = one.column, half = not one.shifted,
            place = 'Row ' .. tostring(one.row + 1) .. ' · ' .. tostring(one.column + 1),
            style = ' background-color: rgba(' .. table.concat({ one.rgb[1], one.rgb[2], one.rgb[3] }, ', ') ..
                ', 0.5);',
            body = "'''" .. one.name .. "'''<br>''" .. said(one.text) .. "''<br><small>" ..
                "'''Unlock Chance:''' " .. T.chance(one.unlock) ..
                "<br>'''Lvl Up Chance:''' " .. T.chance(one.levelUp) ..
                "<br>'''Lvl Up Chance Scale:''' " .. T.amount(one.levelUpScale) .. 'x per level</small>' }
    end
    return T.cards(frame, { columns = columns, cards = cards })
end

return p