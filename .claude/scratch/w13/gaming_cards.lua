-- One page of Superbits as a board of cards: the screen's rows of 6, each card
-- a numbered tile with a key below it on a narrow screen.
function p.superbitCards(frame)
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
function p.paletteCards(frame)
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

