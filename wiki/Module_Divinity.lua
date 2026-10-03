-- Draws Divinity's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Divinity/data.json and is written by the bot from the
-- game's own lists and rules. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.offerings  each offering's cost in Divinity points, by divines pleased
--              before it and by its odds
-- p.styles     the meditation styles: the level each opens at, and the game's text

local data = mw.loadJsonData('Module:Divinity/data.json')
local T = require('Module:GameTable')

local p = {}

function p.offerings(frame)
    local columns = { { id = 'pleased', head = 'Divines Pleased Before' } }
    for at, odds in ipairs(data.odds) do
        columns[#columns + 1] = { id = 'c' .. at, head = string.format('%g%%', odds * 100) }
    end
    local rows = {}
    for _, one in ipairs(data.offerings) do
        local cells = { pleased = string.format('%d', one.pleased) }
        for at, cost in ipairs(one.costs) do cells['c' .. at] = T.amount(cost) end
        rows[#rows + 1] = { key = one.pleased, cells = cells }
    end
    return T.draw(frame, { name = 'offerings', class = 'wikitable mw-collapsible', rows = rows, columns = columns })
end

function p.styles(frame)
    local rows = {}
    for _, one in ipairs(data.styles) do
        rows[#rows + 1] = { key = one.name, cells = {
            style = '[[File:Divinity Style ' .. one.name .. '.png|57px|link=]]',
            level = one.level and T.amount(one.level) or '&mdash;', text = T.text(one.text),
        } }
    end
    return T.draw(frame, { name = 'styles', rows = rows, columns = {
        { id = 'style', head = 'Style' }, { id = 'level', head = 'Level Requirement' }, { id = 'text', head = 'Description' } } })
end

return p
