-- Draws the Post Office's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:PostOffice/data.json and is written by the bot from
-- the game's own lists and rules. Do not edit that page: the next run replaces
-- it. This module is safe to edit -- it is presentation. The wiki's own words
-- live on Data:Post Office Notes (see Template:TableNote): each shipment's
-- picture, and the rows the editors place between the shipments.
--
-- p.streaks     streaks from= to=: the bonus boxes a completed order adds
-- p.boxes       shipments from= to= (by their place in the game's list, from 1),
--               caption=: each bonus with the most boxes the shipment takes
-- p.orders      company=: what the company's orders ask for, at streak 0
-- p.rewards     company=: what its rewards pay, one pick's chance, and the
--               shipments that put each on offer
-- p.calculator  shipments from= to=: one {{Boxdata}} per shipment, for the
--               calculator page

local data = mw.loadJsonData('Module:PostOffice/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

local NOTES = 'Data:Post Office Notes'

local function number(value)
    return string.format('%.10g', value)
end

--- A shipment's picture, from the notes: `picture=Fight Shipment`.
local function picture(notes, box)
    local note = notes.get('boxes', box.name) or {}
    return note.picture
end

function p.streaks(frame)
    local from = tonumber(frame.args.from) or 5
    local to = tonumber(frame.args.to) or 50
    -- One column a streak, as the Post Office lists them across.
    local columns, cells = { { id = 'what', head = 'Streak' } }, { what = "'''Extra Boxes'''" }
    for _, one in ipairs(data.streaks) do
        if one.streak >= from and one.streak <= to then
            local id = 'streak' .. string.format('%d', one.streak)
            columns[#columns + 1] = { id = id, head = T.amount(one.streak), align = 'center' }
            cells[id] = '+' .. T.amount(one.boxes)
        end
    end
    -- Any streak, from the bot's formula: one box, over the call that starts at
    -- the first listed streak (an article splits the streaks over several calls).
    local first = data.streaks[1] and data.streaks[1].streak or 5
    local box = (data.streakFormula and from <= first) and T.atLevel({ name = 'streaks', label = 'Streak', min = 0,
        outputs = { { label = 'Extra Boxes', formula = data.streakFormula } } }) or ''
    return box .. T.draw(frame, { name = 'streaks', form = 'table', class = 'wikitable', style = 'text-align: center; min-width:50%',
        rows = { { key = 'boxes', cells = cells } }, columns = columns })
end

function p.boxes(frame)
    local from = tonumber(frame.args.from) or 1
    local to = tonumber(frame.args.to) or #data.boxes
    local notes = T.notes(NOTES)
    -- Every shipment's notes marked as read, so a note on a shipment another
    -- call draws is not reported as matching none.
    for _, box in ipairs(data.boxes) do
        notes.get('boxes', box.name)
        notes.get('boxes', 'before ' .. box.name)
    end
    local rows = {}
    for at, box in ipairs(data.boxes) do
        if at >= from and at <= to then
            local cells = {
                name = '[[Post Office/calculator#' .. box.name .. '|' .. box.name .. ']]',
                most = T.amount(box.most),
            }
            local shown = picture(notes, box)
            cells.image = shown and ('[[File:' .. shown .. '.png|50px]]') or ''
            for which, bonus in ipairs(box.bonuses) do
                -- The bonus by boxes spent in this box, counted from the boxes past
                -- its threshold (none below it), and its value at the box's cap.
                if bonus.fill then
                    local after = -(bonus.fill.offset or 0)
                    -- A unit the text opens with (`% Fight AFK Gains`) follows the number unspaced.
                    local gap = bonus.text:sub(1, 1) == '%' and '' or ' '
                    cells['bonus' .. which] = '+' .. PerLevel.text(bonus.fill) .. gap .. bonus.text ..
                        '<br><small>' .. (after > 0 and ('From ' .. T.amount(after) .. ' boxes; ') or '') ..
                        'at most +' .. T.amount(bonus.atMost) .. '</small>'
                else
                    cells['bonus' .. which] = '+' .. T.amount(bonus.atMost) .. ' ' .. bonus.text
                end
            end
            rows[#rows + 1] = { key = box.name, cells = cells, placeholder = 'Boxes', maxLevel = box.most }
        end
    end
    local caption = frame.args.caption or ''
    return T.draw(frame, { name = 'boxes', notes = notes, class = 'wikitable sortable mw-collapsible',
        style = 'width:100%;',
        caption = caption ~= '' and ('<span id="' .. caption .. '">' .. caption .. '</span>') or nil,
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'bonus1', head = 'Bonus 1' }, { id = 'bonus2', head = 'Bonus 2' },
            { id = 'bonus3', head = 'Bonus 3' }, { id = 'most', head = 'Maximum Boxes' } },
        rows = rows })
end

local function company(name)
    for _, one in ipairs(data.companies) do
        if one.name == name then return one end
    end
    error('Module:PostOffice: no company ' .. tostring(name))
end

function p.orders(frame)
    local rows = {}
    for _, one in ipairs(company(frame.args.company).orders) do
        rows[#rows + 1] = { key = one.item, cells = {
            item = '{{ItemDisplay|' .. one.item .. '}}',
            base = T.amount(one.base),
        }, attrs = { base = 'style="text-align:center;"' } }
    end
    return T.draw(frame, { name = 'orders', class = 'wikitable sortable mw-collapsible mw-collapsed',
        caption = 'Orders',
        columns = { { id = 'item', head = 'Item' }, { id = 'base', head = 'Base Amount' } },
        rows = rows })
end

function p.rewards(frame)
    local rows = {}
    for _, one in ipairs(company(frame.args.company).rewards) do
        rows[#rows + 1] = { key = one.item, cells = {
            item = '{{ItemDisplay|' .. one.item .. '}}',
            quantity = T.amount(one.quantity),
            chance = T.chance(one.chance),
            least = T.amount(one.leastShipments),
        }, attrs = { quantity = 'style="text-align:center;"' } }
    end
    return T.draw(frame, { name = 'rewards', class = 'wikitable sortable mw-collapsible mw-collapsed',
        caption = 'Rewards',
        columns = { { id = 'item', head = 'Item' }, { id = 'quantity', head = 'Base Amount' },
            { id = 'chance', head = '{{Tooltip|The chance one pick lands on this reward once ' ..
                'every reward is on offer, counted from the game\'s own pick.|Chance|symbol=?|nocolor=y}}' },
            { id = 'least', head = '{{Tooltip|Some items cannot be rolled until a minimum number ' ..
                'of shipments have been completed.|Min Ship #|symbol=?|nocolor=y}}' } },
        rows = rows })
end

function p.calculator(frame)
    local from = tonumber(frame.args.from) or 1
    local to = tonumber(frame.args.to) or #data.boxes
    local notes = T.notes(NOTES)
    local out = {}
    for at, box in ipairs(data.boxes) do
        if at >= from and at <= to then
            local args = { name = box.name, fileName = picture(notes, box) or '', max = number(box.most) }
            for which, bonus in ipairs(box.bonuses) do
                local x, y = ({ 'x', 'y', 'z' })[which] .. '1', ({ 'x', 'y', 'z' })[which] .. '2'
                args['textArr' .. which] = bonus.text
                args['form' .. which] = bonus.curve
                args[x], args[y] = number(bonus.x1), number(bonus.x2)
                -- BonusAmount rounds the boxes past the threshold (24.9), so a
                -- whole count of boxes starts counting at 25.
                if which > 1 then args['offset' .. which] = number(math.floor(bonus.after + 0.5)) end
            end
            out[#out + 1] = frame:expandTemplate { title = 'Boxdata', args = args }
        end
    end
    return table.concat(out, '\n\n')
end

return p
