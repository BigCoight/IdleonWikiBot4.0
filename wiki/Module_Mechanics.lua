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
-- p.slots    the family level each character slot opens at (from=, to=)

local data = mw.loadJsonData('Module:Mechanics/data.json')
local T = require('Module:GameTable')

local p = {}

function p.drops(frame)
    local lang = mw.getContentLanguage()
    local rows = {}
    for _, one in ipairs(data.drops) do
        -- The data's "1" key is the number 1 once loaded.
        rows[#rows + 1] = { key = one.dropRate, cells = {
            rate = one.dropRate < 1000 and string.format('%.2f', one.dropRate) or lang:formatNum(one.dropRate),
            half = T.amount(one.byChance['0.5']), whole = T.amount(one.byChance[1] or one.byChance['1']),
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

-- Character slots from= to= (from 1): the family level each opens at, and the
-- average character level that is, rounded up. A slot the game does not open is N/A.
function p.slots(frame)
    local first, last = tonumber(frame.args.from) or 1, tonumber(frame.args.to) or 6
    local columns = { { id = 'what', head = 'Character' } }
    local total, average = { what = '<b>Total Family Level</b>' }, { what = '<b>Average Character Level</b>' }
    for slot = first, last do
        local id = 's' .. string.format('%d', slot)
        local level = data.slots[slot]
        columns[#columns + 1] = { id = id, head = string.format('%d', slot) }
        total[id] = level and T.amount(level) or 'N/A'
        average[id] = (level and slot > 1) and T.amount(math.ceil(level / (slot - 1))) or 'N/A'
    end
    return T.draw(frame, { name = 'slots', form = 'table', style = 'text-align: center;', columns = columns,
        rows = { { key = 'total', cells = total }, { key = 'average', cells = average } } })
end

return p