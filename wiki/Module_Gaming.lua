-- Draws Gaming's Superbits and Palette from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Gaming/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.superbits  one page of Superbits as the screen lays it out (page=0, 1, 2)
-- p.palette    the Palette board, colour by colour as the screen lays it out
--
-- Both are boards (Module:GameTable's p.cards): the game's shape on every
-- screen, full text on a wide one, numbered tiles and a key on a phone.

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

-- One page of Superbits as a board of cards: the screen's rows of 6, each card
-- a numbered tile with a key below it on a narrow screen.
function p.superbits(frame)
    local page = tonumber(frame.args.page) or 0
    local cards, columns = {}, 0
    for _, one in ipairs(data.superbits) do
        if one.page == page then
            columns = math.max(columns, one.column + 1)
            cards[#cards + 1] = { row = one.row, column = one.column,
                body = "'''" .. title(one.name) .. "'''<br>''" .. said(one.text) .. "''<br>" .. cost(one.cost) }
        end
    end
    return T.cards(frame, { id = 'superbits-' .. tostring(page), columns = columns, cards = cards })
end

-- The Palette as a board of cards: the board's alternating rows of 7 and 8 (a
-- row of 7 sits half a colour over), each card a numbered tile in its own
-- colour with a key below it on a narrow screen.
function p.palette(frame)
    local cards, columns = {}, 0
    for _, one in ipairs(data.palette) do
        columns = math.max(columns, one.column + 1)
        cards[#cards + 1] = { row = one.row, column = one.column, half = not one.shifted,
            style = ' background-color: rgba(' .. table.concat({ one.rgb[1], one.rgb[2], one.rgb[3] }, ', ') ..
                ', 0.5);',
            body = "'''" .. one.name .. "'''<br>''" .. said(one.text) .. "''<br><small>" ..
                "'''Unlock Chance:''' " .. T.chance(one.unlock) ..
                "<br>'''Lvl Up Chance:''' " .. T.chance(one.levelUp) ..
                "<br>'''Lvl Up Chance Scale:''' " .. T.amount(one.levelUpScale) .. 'x per level</small>' }
    end
    return T.cards(frame, { id = 'palette', columns = columns, cards = cards })
end

return p