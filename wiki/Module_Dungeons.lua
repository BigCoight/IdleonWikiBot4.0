-- Draws the Dungeons page's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Dungeons/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.ranks  every Dungeon rank's icon, ten to a row

local data = mw.loadJsonData('Module:Dungeons/data.json')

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
    local out = { "{| class='wikitable'", '! + !! 0 !! 1 !! 2 !! 3 !! 4 !! 5 !! 6 !! 7 !! 8 !! 9' }
    for tens = 0, most, 10 do
        out[#out + 1] = '|-'
        out[#out + 1] = '!' .. tostring(tens)
        local cells = {}
        for units = 0, 9 do
            local icon = icons[tens + units]
            cells[#cells + 1] = icon and ('{{Icons|' .. icon .. '|20}}') or ' '
        end
        out[#out + 1] = '|' .. table.concat(cells, '||')
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

return p