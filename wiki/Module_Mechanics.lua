-- Draws tables of the game's general rules from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Mechanics/data.json and is written by the bot from the
-- game's own rules. Do not edit that page: the next run replaces it. This module
-- is safe to edit -- it is presentation.
--
-- p.drops    the drops one kill gives on average, by drop rate, for a drop of
--            50% and of 100%
-- p.giants   the chance a giant monster spawns, by giants already spawned
--            (from= and to=, 0 to the last by default)
-- p.library  the Talent Book Library's VIP talents and the membership each needs

local data = mw.loadJsonData('Module:Mechanics/data.json')
local T = require('Module:GameTable')

local p = {}

function p.drops(frame)
    local rows = {}
    for _, one in ipairs(data.drops) do
        rows[#rows + 1] = { key = one.dropRate, cells = {
            rate = string.format('%.2f', one.dropRate),
            half = T.amount(one.byChance['0.5']), whole = T.amount(one.byChance['1']),
        } }
    end
    return T.draw(frame, { name = 'drops', caption = frame.args.caption or 'Drops a Kill by Drop Rate', rows = rows, columns = {
        { id = 'rate', head = 'Drop Rate' }, { id = 'half', head = 'A 50% Drop' }, { id = 'whole', head = 'A 100% Drop' } } })
end

function p.giants(frame)
    local from, to = tonumber(frame.args.from) or 0, tonumber(frame.args.to) or math.huge
    local rows = {}
    for _, one in ipairs(data.giants) do
        if one.spawned >= from and one.spawned <= to then
            rows[#rows + 1] = { key = one.spawned, cells = {
                count = string.format('%d', one.spawned), chance = T.chance(one.chance),
            } }
        end
    end
    return T.draw(frame, { name = 'giants', class = 'wikitable mw-collapsible', style = 'min-width:400px;',
        caption = frame.args.caption or 'Spawn Chance', rows = rows, columns = {
            { id = 'count', head = 'Spawn Count' }, { id = 'chance', head = 'Spawn Chance' } } })
end

function p.library(frame)
    local rows = {}
    for _, one in ipairs(data.library) do
        rows[#rows + 1] = { key = one.talent, cells = {
            talent = '{{TalentIcon|' .. one.talent .. '|Special Talents|y}}',
            membership = T.amount(one.membership) .. '%',
        } }
    end
    return T.draw(frame, { name = 'library', rows = rows, columns = {
        { id = 'talent', head = 'Talent' }, { id = 'membership', head = 'VIP Membership % Required', align = 'center' } } })
end

return p
