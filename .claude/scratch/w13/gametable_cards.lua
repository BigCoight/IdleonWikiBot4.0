--- Cards laid out as a game's board on a wide screen, two to a row on a narrow
--- one (Template:GameTable/cards.css). Each card spans two of the board's
--- half-columns, so a row the game draws half a card across sits half a
--- column over. `spec` holds:
---   columns   the board's width in cards
---   cards     a list of { row = 0.., column = 0.., half = true for a card
---             set half a card to the right, place = its label on a narrow
---             screen, style = the card's own CSS, body = its wikitext },
---             in the game's order
function p.cards(frame, spec)
    local out = {
        frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/cards.css' }),
        '<div class="gt-cards" style="grid-template-columns: repeat(' .. tostring(spec.columns * 2) ..
            ', minmax(0, 1fr))">',
    }
    for _, card in ipairs(spec.cards) do
        local start = card.column * 2 + 1 + (card.half and 1 or 0)
        out[#out + 1] = '<div class="gt-card" style="grid-row: ' .. tostring(card.row + 1) ..
            '; grid-column: ' .. tostring(start) .. ' / span 2;' .. (card.style or '') .. '">' ..
            '<div class="gt-card-place">' .. (card.place or '') .. '</div>\n' .. card.body .. '\n</div>'
    end
    out[#out + 1] = '</div>'
    return frame:preprocess(table.concat(out, '\n'))
end

