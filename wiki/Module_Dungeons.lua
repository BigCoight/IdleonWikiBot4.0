-- Draws the Dungeons page's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Dungeons/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.ranks  every Dungeon rank's icon, ten to a row

local data = mw.loadJsonData('Module:Dungeons/data.json')
local T = require('Module:GameTable')

local p = {}

-- The game ships ranks 72 to 79 with the same picture as rank 71, byte for
-- byte; the wiki holds it once, as Dung_Rank71.
local SAME = { Dung_Rank72 = 'Dung_Rank71', Dung_Rank73 = 'Dung_Rank71', Dung_Rank74 = 'Dung_Rank71',
    Dung_Rank75 = 'Dung_Rank71', Dung_Rank76 = 'Dung_Rank71', Dung_Rank77 = 'Dung_Rank71',
    Dung_Rank78 = 'Dung_Rank71', Dung_Rank79 = 'Dung_Rank71' }

-- Every rank the game ships an icon for, ten to a row: the row's heading is
-- its tens, the column's its units, so rank 23 is in row 20, column 3.
function p.ranks(frame)
    local icons, most = {}, 0
    for _, one in ipairs(data.ranks) do
        icons[one.rank] = SAME[one.icon] or one.icon
        most = math.max(most, one.rank)
    end
    local columns = { { id = 'tens', head = '+' } }
    for units = 0, 9 do columns[#columns + 1] = { id = 'u' .. units, head = tostring(units) } end
    local rows = {}
    for tens = 0, most, 10 do
        local cells = { tens = "'''" .. tostring(tens) .. "'''" }
        for units = 0, 9 do
            local icon = icons[tens + units]
            cells['u' .. units] = icon and ('{{Icons|' .. icon .. '|20}}') or ''
        end
        rows[#rows + 1] = { key = tens, cells = cells }
    end
    -- A grid read by its row and column headings: it stays a table.
    return T.draw(frame, { name = 'ranks', form = 'table', columns = columns, rows = rows })
end

return p