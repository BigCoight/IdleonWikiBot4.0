-- Draws Island Expeditions' tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Islands/data.json and is written by the bot from the
-- game's own lists and rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.costs    each island's unlock cost, by the islands unlocked before it
-- p.shimmer  Shimmer Island's challenges: the score for the shimmers a
--            challenge starts at, and for the most it gives

local data = mw.loadJsonData('Module:Islands/data.json')
local T = require('Module:GameTable')

local p = {}

function p.costs(frame)
    local columns = { { id = 'island', head = 'Island' } }
    local width = 0
    for _, one in ipairs(data.islands) do
        local n = 0
        for _ in ipairs(one.costs) do n = n + 1 end
        width = math.max(width, n)
    end
    for at = 1, width do
        columns[#columns + 1] = { id = 'c' .. at, head = at == 1 and 'Base' or string.format('%d', at - 1) }
    end
    local rows = {}
    for _, one in ipairs(data.islands) do
        local cells = { island = '[[File:' .. one.name .. '.png|link=]] ' .. one.name }
        for at, cost in ipairs(one.costs) do cells['c' .. at] = T.amount(cost) end
        rows[#rows + 1] = { key = one.name, cells = cells }
    end
    return T.draw(frame, { name = 'costs', class = 'wikitable mw-collapsible', rows = rows, columns = columns,
        caption = frame.args.caption or 'Islands Unlock Cost Based On How Many Islands Been Unlocked Before' })
end

function p.shimmer(frame)
    local rows = {}
    for _, one in ipairs(data.shimmer) do
        rows[#rows + 1] = { key = one.challenge, cells = {
            challenge = one.challenge, threshold = T.amount(one.threshold), most = T.amount(one.scoreForMost),
        } }
    end
    local first = data.shimmer[1] or { shimmers = 10, most = 40 }
    return T.draw(frame, { name = 'shimmer', class = 'wikitable mw-collapsible', rows = rows,
        caption = frame.args.caption or 'Possible Shimmer Island Challenges', columns = {
            { id = 'challenge', head = 'Challenge' },
            { id = 'threshold', head = 'Required For ' .. string.format('%d', first.shimmers) .. ' Shimmers' },
            { id = 'most', head = 'For Max. ' .. string.format('%d', first.most) .. ' Shimmers' } } })
end

return p
