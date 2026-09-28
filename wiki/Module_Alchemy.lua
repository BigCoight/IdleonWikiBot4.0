-- Draws the cauldrons' bubbles from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Alchemy/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Alchemy Notes (see Template:TableNote).
--
-- p.bubbles   one cauldron's bubbles (cauldron=Power Cauldron ... Kazam Cauldron)
--             as {{Bubble}} cards, which calculate a bubble's bonus and cost;
--             raw=1 returns the calls unexpanded

local data = mw.loadJsonData('Module:Alchemy/data.json')
local T = require('Module:GameTable')

local p = {}

-- The liquids by the game's number.
local LIQUIDS = { 'Water Droplets', 'Liquid Nitrogen', 'Trench Seawater', 'Toxic Mercury' }

-- The card's parameters, in the order the calls write them. A TableNote argument
-- named after one replaces it.
local PARAMS = { 'number', 'name', 'bonus', 'material1', 'icon1', 'spice1', 'material2', 'matType', 'baseCost',
    'x1', 'x2', 'func', 'notes' }

local function figure(value)
    return value and string.format('%.10g', value) or ''
end

-- The territory a spice is foraged from, by the spice's number (territory i
-- forages spice i): its name is the wiki's, on Breeding's notes page.
local function territory(id)
    local breeding = mw.loadJsonData('Module:Breeding/data.json')
    local one = breeding.territories[(tonumber(id) or -1) + 1]
    if not one then return nil end
    return (T.notes('Data:Breeding Notes').get('territories', one.group) or {}).territory
end

-- The card's first material and its matType: an item by name, bits (2), a
-- crop by the game's picture (FarmCrop<id>), a spice by its territory, a
-- sailing treasure, Jade or a summoning essence by the wiki's icon.
local function first(need, values)
    if need.kind == 'Liquid' then
        values.material1 = LIQUIDS[tonumber(need.id)]
        return '1'
    elseif need.kind == 'Item' and need.id == 'Bits' then
        values.material1 = need.name
        return '2'
    elseif need.kind == 'Item' and need.name == 'Not Yet' then
        -- The game's name for a material it has not chosen: shown by its id.
        values.icon1 = need.id
    elseif need.kind == 'Item' then
        values.material1 = need.name or need.id
    elseif need.kind == 'Crop' then
        values.icon1 = 'FarmCrop' .. string.format('%.0f', tonumber(need.id))
    elseif need.kind == 'Spice' then
        values.spice1 = territory(need.id)
    elseif need.kind == 'SailTreasure' then
        values.icon1 = 'Sailing Treasure ' .. need.id
    elseif need.kind == 'Jade' then
        values.icon1 = 'Jade Coin'
    elseif need.kind == 'Summon' then
        values.icon1 = 'Summoning Item ' .. string.format('%.0f', tonumber(need.id) + 1)
    end
    return '0'
end

function p.bubbles(frame)
    local wanted = frame.args.cauldron
    local notes = T.notes('Data:Alchemy Notes')
    local out = {}
    for _, one in ipairs(data.cauldrons[wanted] or {}) do
        -- The card fills { with its bonus; the game writes some values as } or $.
        local bonus = one.text
        if not bonus:find('{', 1, true) then bonus = bonus:gsub('[}%$]', '{', 1) end
        bonus = bonus:gsub('%s*@%s*', ' ')
        -- The game's font draws ] as a superscript 2 (BUG] is Bug²).
        local values = { number = figure(one.number), name = (T.name(one.name):gsub('%]', '²')), bonus = bonus,
            x1 = figure(one.x1), x2 = figure(one.x2), func = one.func or '' }
        local types, costs = {}, {}
        for at, need in ipairs(one.materials) do
            if at == 1 then
                types[#types + 1] = first(need, values)
            else
                values['material' .. at] = need.kind == 'Liquid' and LIQUIDS[tonumber(need.id)] or need.name or need.id
                types[#types + 1] = need.kind == 'Liquid' and '1' or '0'
            end
            costs[#costs + 1] = figure(need.quantity)
        end
        values.matType = table.concat(types, ',')
        values.baseCost = table.concat(costs, ',')
        -- Notes name a bubble as the game does, with ] as ² (BUG² for BUG]).
        local note = notes.get(wanted, (one.name:gsub('%]', '²'))) or {}
        -- A note naming the first material another way stands in for the drawn one.
        if (note.icon1 and note.icon1 ~= '') or (note.spice1 and note.spice1 ~= '') then
            values.material1, values.icon1 = nil, nil
        end
        local call = { '{{Bubble' }
        for _, param in ipairs(PARAMS) do
            local value = (note[param] and note[param] ~= '') and note[param] or values[param]
            if value and value ~= '' then call[#call + 1] = param .. '=' .. value end
        end
        out[#out + 1] = table.concat(call, '\n|') .. '}}'
    end
    for _, line in ipairs(notes.problems(wanted or '')) do out[#out + 1] = line end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

return p
