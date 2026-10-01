--- A game's board of cards, in the board's shape on every screen
--- (Template:GameTable/styles.css). On a wide screen each card holds its full
--- text; on a narrow one each is a numbered tile linking to its line in a key
--- drawn below the board. Each card spans two of the board's half-columns, so a
--- row the game draws half a card across sits half a column over. `spec` holds:
---   id        the board's anchor, unique on the page; key lines are id-1, id-2..
---   columns   the board's width in cards
---   cards     a list of { row = 0.., column = 0.., half = true for a card
---             set half a card to the right, style = the card's own CSS,
---             body = its wikitext }, in the game's order, which numbers them
function p.cards(frame, spec)
    local board = {
        '<div class="gt-cards" id="' .. spec.id .. '" style="grid-template-columns: repeat(' ..
            tostring(spec.columns * 2) .. ', minmax(0, 1fr))">',
    }
    local key = { '<div class="gt-cards-key">' }
    for number, card in ipairs(spec.cards) do
        local anchor = spec.id .. '-' .. tostring(number)
        local start = card.column * 2 + 1 + (card.half and 1 or 0)
        local style = card.style or ''
        board[#board + 1] = '<div class="gt-card" style="grid-row: ' .. tostring(card.row + 1) ..
            '; grid-column: ' .. tostring(start) .. ' / span 2;' .. style .. '">' ..
            '<div class="gt-card-number">[[#' .. anchor .. '|' .. tostring(number) .. ']]</div>' ..
            '<div class="gt-card-text">\n' .. card.body .. '\n</div></div>'
        key[#key + 1] = '<div class="gt-cards-line" id="' .. anchor .. '" style="' .. style .. '">' ..
            '<div class="gt-cards-line-number">[[#' .. spec.id .. '|' .. tostring(number) .. ']]</div>' ..
            '<div>\n' .. card.body .. '\n</div></div>'
    end
    board[#board + 1] = '</div>'
    key[#key + 1] = '</div>'
    return frame:preprocess(frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        '\n' .. table.concat(board, '\n') .. '\n' .. table.concat(key, '\n'))
end

