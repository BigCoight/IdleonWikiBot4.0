-- Draws the equipment sets from the data IdleonWikiBot publishes.
--
-- The data lives at Module:SetBonuses/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.sets  every set in the game's order: the armour it needs worn, how many of
--         its tools and weapons, and its bonus

local data = mw.loadJsonData('Module:SetBonuses/data.json')
local T = require('Module:GameTable')

local p = {}

local function items(list)
    local out = {}
    for _, name in ipairs(list) do out[#out + 1] = '{{ItemDisplay|' .. name .. '}}' end
    return out
end

-- "1 of" a set's tools or weapons, the choices listed after it.
local function some(count, list, word)
    if count == 0 or #items(list) == 0 then return nil end
    local choices = {}
    for _, name in ipairs(list) do choices[#choices + 1] = '[[' .. name .. ']]' end
    return string.format('%d', count) .. ' ' .. word .. (count == 1 and '' or 's') ..
        ' of: <small>' .. table.concat(choices, ', ') .. '</small>'
end

function p.sets(frame)
    local rows = {}
    for _, one in ipairs(data.sets) do
        local needs = items(one.armour)
        local tools = some(one.toolsRequired, one.tools, 'tool')
        local weapons = some(one.weaponsRequired, one.weapons, 'weapon')
        if tools then needs[#needs + 1] = tools end
        if weapons then needs[#needs + 1] = weapons end
        rows[#rows + 1] = { key = one.name, cells = {
            name = one.name, requirements = table.concat(needs, ' , '), bonus = T.text(one.text, T.base(one.bonus)),
        } }
    end
    return T.draw(frame, { name = 'sets', rows = rows, columns = {
        { id = 'name', head = 'Name' }, { id = 'bonus', head = 'Bonus', role = 'long' },
        { id = 'requirements', head = 'Requirements', role = 'long' } } })
end

return p