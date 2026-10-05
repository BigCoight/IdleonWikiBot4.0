-- Draws the random events from the data IdleonWikiBot publishes.
--
-- The data lives at Module:RandomEvents/data.json and is written by the bot
-- from the game's own lists. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation. The wiki's own facts live
-- on Data:Random Events Notes (see Template:TableNote): each event's name, which
-- names its picture, and its task line.
--
-- p.events  every random event: its picture, its unique drops and their
--           chances, its task.

local data = mw.loadJsonData('Module:RandomEvents/data.json')
local T = require('Module:GameTable')

local p = {}

function p.events(frame)
    local notes = T.notes('Data:Random Events Notes')
    local rows = {}
    for _, one in ipairs(data.events) do
        local named = (notes.get('events', one.event) or {}).event or one.boss
        local drops = {}
        for _, reward in ipairs(one.rewards) do
            drops[#drops + 1] = '{{ItemDisplay|' .. reward.item .. '}} (' .. T.chance(reward.chance) .. ')'
        end
        rows[#rows + 1] = { key = one.event, cells = {
            picture = '[[File:RE - ' .. named .. '.png|link=|' .. named .. ']]',
            rewards = table.concat(drops, ', '),
            task = '',
        } }
    end
    return T.draw(frame, { name = 'events', notes = notes, rows = rows, columns = {
        { id = 'picture', head = 'Event' }, { id = 'rewards', head = 'Unique Rewards' }, { id = 'task', head = 'Task' } } })
end

return p
