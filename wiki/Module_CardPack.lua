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

local function pack(id)
    for _, one in ipairs(data.packs) do
        if one.pack == id then return one end
    end
    error('Module:CardPack: no pack ' .. tostring(id))
end

local function packs(frame)
    local out = {}
    for id in mw.text.gsplit(frame.args.packs or '', ',', true) do
        id = mw.text.trim(id)
        if id ~= '' then out[#out + 1] = pack(id) end
    end
    return out
end

--- The pack's first roll, and its last where the last card is a roll of its own.
local function first(one) return one.rolls[1] end
local function last(one)
    local found
    for _, rolled in ipairs(one.rolls) do found = rolled end
    return found
end

--- Each card set's share of a pack's first pulls, for a new account.
--- packs=<pack ids, comma-separated, in the columns' order>, caption=
function p.sets(frame)
    local chosen = packs(frame)
    local share = {}
    for at, one in ipairs(chosen) do
        share[at] = {}
        for _, card in ipairs(first(one).cards) do
            share[at][card.set] = (share[at][card.set] or 0) + card.chance
        end
    end
    local columns = { { id = 'image', head = 'Img' }, { id = 'set', head = 'Card Set' } }
    for at, one in ipairs(chosen) do columns[#columns + 1] = { id = 'pack' .. at, head = one.name } end
    local rows = {}
    for _, set in ipairs(data.sets) do
        local cells, any = { image = '[[File:' .. set .. ' Cardset.png|alt=|frameless]]', set = set .. ' Cards' }, false
        for at = 1, #chosen do
            cells['pack' .. at] = T.chance(share[at][set])
            if share[at][set] then any = true end
        end
        if any then rows[#rows + 1] = { key = set, cells = cells } end
    end
    return T.draw(frame, { name = 'sets', notes = T.notes('Data:Card Pack Notes'), class = 'wikitable',
        caption = frame.args.caption, columns = columns, rows = rows })
end

--- Each boss card's share of a pack's boss pulls: its last roll where the last
--- card is a roll of its own, else its first; the header gives how often a pull
--- is a boss card at all. packs=, caption=
function p.bosses(frame)
    local chosen = packs(frame)
    local share, order, seen, bosses = {}, {}, {}, {}
    for at, one in ipairs(chosen) do
        share[at] = {}
        local total = 0
        for _, card in ipairs(last(one).cards) do
            if card.set == 'Bosses' then total = total + card.chance end
        end
        for _, card in ipairs(last(one).cards) do
            if card.set == 'Bosses' and total > 0 then
                share[at][card.card] = card.chance / total
                if not seen[card.card] then seen[card.card] = true; order[#order + 1] = card.card end
            end
        end
        bosses[at] = 0
        for _, card in ipairs(first(one).cards) do
            if card.set == 'Bosses' then bosses[at] = bosses[at] + card.chance end
        end
    end
    local columns = { { id = 'card', head = 'Card' } }
    for at, one in ipairs(chosen) do
        columns[#columns + 1] = { id = 'pack' .. at, head = one.name ..
            (bosses[at] > 0 and ('<br><small>a boss card: ' .. T.chance(bosses[at]) .. '</small>') or '') }
    end
    local rows = {}
    for _, name in ipairs(order) do
        local cells = { card = '{{ItemDisplay|' .. name .. '}}' }
        for at = 1, #chosen do cells['pack' .. at] = T.chance(share[at][name]) end
        rows[#rows + 1] = { key = name, cells = cells }
    end
    return T.draw(frame, { name = 'bosses', notes = T.notes('Data:Card Pack Notes'), class = 'wikitable',
        caption = frame.args.caption, columns = columns, rows = rows })
end

return p