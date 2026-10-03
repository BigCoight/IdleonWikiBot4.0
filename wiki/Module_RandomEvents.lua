-- Draws the random events from the data IdleonWikiBot publishes.
--
-- The data lives at Module:RandomEvents/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:Random Events Notes (see Template:TableNote): each event's name, which
-- names its picture, and its task line.
--
-- p.events  every random event: its picture, its unique drops and their
--           chances, its task. Each drop also stores its source for the item's
--           page ({{Sources/datarow}}), with the event's name.

local data = mw.loadJsonData('Module:RandomEvents/data.json')
local T = require('Module:GameTable')

local p = {}

function p.events(frame)
    local notes = T.notes('Data:Random Events Notes')
    local rows = {}
    for _, one in ipairs(data.events) do
        local named = (notes.get('events', one.event) or {}).event or one.boss
        local drops, stored = {}, {}
        for _, reward in ipairs(one.rewards) do
            drops[#drops + 1] = '{{ItemDisplay|' .. reward.item .. '}} (' .. T.chance(reward.chance) .. ')'
            stored[#stored + 1] = '{{Sources/datarow|Item=' .. reward.item .. '|SpecialText=' .. named .. '}}'
        end
        rows[#rows + 1] = { key = one.event, cells = {
            picture = '[[File:RE - ' .. named .. '.png|link=|' .. named .. ']]',
            rewards = table.concat(drops, ', ') .. table.concat(stored),
            task = '',
        } }
    end
    return T.draw(frame, { name = 'events', notes = notes, rows = rows, columns = {
        { id = 'picture', head = 'Event' }, { id = 'rewards', head = 'Unique Rewards' }, { id = 'task', head = 'Task' } } })
end

return p
