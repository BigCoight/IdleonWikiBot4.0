-- Draws what reading a Birthday Card drops, from the data IdleonWikiBot publishes.
--
-- The data lives at Module:BirthdayCard/data.json and is written by the bot from
-- the game's own code. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.drops  caption=: each drop in the code's order, how many, and its chance.
--          A recipe drop is the anvil recipe for the item named.

local data = mw.loadJsonData('Module:BirthdayCard/data.json')
local T = require('Module:GameTable')

local p = {}

function p.drops(frame)
    local rows = {}
    for at, one in ipairs(data.drops) do
        local item = '{{ItemDisplay|' .. one.item .. '}}'
        rows[#rows + 1] = { key = at, cells = {
            item = one.recipe and (item .. ' recipe') or (T.amount(one.quantity) .. 'x ' .. item),
            chance = T.chance(one.chance),
        } }
    end
    return T.draw(frame, { name = 'drops', form = 'table', class = 'wikitable',
        caption = frame.args.caption or 'Birthday Card Drops', rows = rows, columns = {
            { id = 'item', head = 'Drop' }, { id = 'chance', head = 'Chance' } } })
end

return p
