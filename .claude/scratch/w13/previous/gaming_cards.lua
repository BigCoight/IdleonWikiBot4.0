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

