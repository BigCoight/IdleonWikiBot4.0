-- Draws the Beanstalk's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Beanstalk/data.json and is written by the bot from the
-- game's own lists and rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.foods     every golden food the Beanstalk takes, in the stalk's order, and the
--             stat its bonus raises
-- p.bonuses   the bonus each stack of a food adds (10,000, 100,000, 1 million),
--             with no golden food multiplier

local data = mw.loadJsonData('Module:Beanstalk/data.json')
local T = require('Module:GameTable')

local p = {}

-- A food's text with the game's mark `[` filled with the range its bonus
-- spans, from the smallest stack to the largest ("by 17.2% → 34.2%").
local function effect(one)
    local unit = one.percent and '%' or ''
    -- Counted as walked: # on a mw.loadJsonData table is 0.
    local first, last
    for _, bonus in ipairs(one.bonuses) do first, last = first or bonus, bonus end
    local range = T.amount(first) .. unit .. ' → ' .. T.amount(last)
    return (tostring(one.effect):gsub('%[', function() return range end, 1))
end

function p.foods(frame)
    local rows = {}
    for at, one in ipairs(data.foods) do
        rows[#rows + 1] = { key = one.food, cells = {
            place = string.format('%d', at), food = '{{ItemDisplay|' .. one.food .. '}}', effect = effect(one),
        } }
    end
    return T.draw(frame, { name = 'foods', caption = frame.args.caption or 'Foods the Beanstalk Takes',
        class = 'wikitable sortable', rows = rows, columns = {
            { id = 'place', head = '#', align = 'center' }, { id = 'food', head = 'Food' }, { id = 'effect', head = 'Effect' } } })
end

-- A stack's size as its column is headed: 10K, 100K, 1M.
local function stack(size)
    if size >= 1e6 then return string.format('%gM', size / 1e6) end
    return string.format('%gK', size / 1e3)
end

function p.bonuses(frame)
    local rows, columns = {}, { { id = 'food', head = 'Food' } }
    for at, size in ipairs(data.foods[1].stacks) do
        columns[#columns + 1] = { id = 'tier' .. at, head = stack(size) .. ' Stack', align = 'center' }
    end
    for _, one in ipairs(data.foods) do
        local cells = { food = '{{ItemDisplay|' .. one.food .. '}}' }
        for at, bonus in ipairs(one.bonuses) do
            cells['tier' .. at] = '+' .. T.amount(bonus) .. (one.percent and '%' or '')
        end
        rows[#rows + 1] = { key = one.food, cells = cells }
    end
    return T.draw(frame, { name = 'bonuses', caption = frame.args.caption or 'Base Bonus by Stack',
        class = 'wikitable sortable', rows = rows, columns = columns })
end

return p
