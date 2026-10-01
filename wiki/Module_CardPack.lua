-- Draws a card pack's odds from the data IdleonWikiBot publishes.
--
-- The data lives at Module:CardPack/data.json and is written by the bot from
-- the game's own code. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own notes live on
-- Data:Card Pack Notes (see Template:TableNote).
--
-- p.odds  pack=<CardPack1..6>, pass=<the pass, from 0>, caption=, notes=yes:
--         each card the pass can give a new account and its chance; under
--         the table, what the odds change with

local data = mw.loadJsonData('Module:CardPack/data.json')
local T = require('Module:GameTable')

local p = {}

--- `a`, `a and b`, `a, b and c`.
local function listed(items)
    if #items <= 1 then return items[1] or '' end
    local head = {}
    for at = 1, #items - 1 do head[at] = items[at] end
    return table.concat(head, ', ') .. ' and ' .. items[#items]
end

local function roll(pack, pass)
    for _, one in ipairs(data.packs) do
        if one.pack == pack then
            for _, rolled in ipairs(one.rolls) do
                for _, at in ipairs(rolled.passes) do
                    if at == pass then return rolled end
                end
            end
            error('Module:CardPack: ' .. pack .. ' has no pass ' .. pass)
        end
    end
    error('Module:CardPack: no pack ' .. tostring(pack))
end

function p.odds(frame)
    local pack, pass = frame.args.pack, tonumber(frame.args.pass) or 0
    local rolled = roll(pack, pass)
    local notes = T.notes('Data:Card Pack Notes')
    local name = pack .. ':' .. rolled.passes[1]
    local rows, shares = {}, nil
    for _, card in ipairs(rolled.cards) do
        -- A pull gives one of a few amounts of the card: its border, drawn
        -- after the card, sets which. The shares are the pack's, the same for
        -- every card; the amounts follow from the card's first-star requirement.
        local amounts, split = {}, {}
        for _, one in ipairs(card.given) do
            amounts[#amounts + 1] = T.amount(one.cards)
            split[#split + 1] = string.format('%.0f%%', one.share * 100)
        end
        shares = shares or split
        rows[#rows + 1] = { key = card.card, cells = {
            card = '{{ItemDisplay|' .. card.card .. '}}',
            rate = T.chance(card.chance),
            given = table.concat(amounts, ' / '),
        } }
    end
    local columns = { { id = 'card', head = 'Card' }, { id = 'rate', head = 'Rate' },
        { id = 'given', head = '{{Tooltip|A pull gives one of these amounts of the card, ' ..
            'as often as the shares say. The larger amounts are whole star tiers.|Cards given (' ..
            table.concat(shares or {}, ' / ') .. ')|symbol=?|nocolor=y}}' } }
    if (frame.args.notes or '') ~= '' then columns[#columns + 1] = { id = 'note', head = 'Notes' } end
    local out = T.draw(frame, { name = name, notes = notes, class = 'wikitable mw-collapsible mw-collapsed',
        caption = frame.args.caption, columns = columns, rows = rows })
    -- Copied out of the data with ipairs: `#` on mw.loadJsonData's tables is 0.
    local reads = {}
    for _, one in ipairs(rolled.dependsOn) do reads[#reads + 1] = one end
    if #reads > 0 then
        out = out .. '\n<small>Rates for a new account; they change with ' .. listed(reads) .. '.</small>'
    end
    -- On a line of its own: a pack page calls this straight after its prose,
    -- where a table's opening {| would not open a table.
    return '\n' .. out
end

return p