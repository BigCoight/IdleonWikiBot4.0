local p = {}

local Lookup = require('Module:ItemLookup')

-- The stamp block's parameters, paired with the `StampData` column that fills
-- each. `material` is not here: it is filled from the join below, the column
-- holding `Grasslands1` where the template wants `Spore Cap`.
local STAMP = {
    { 'func', 'ScalingFunc' },
    { 'x1', 'ScalingX1' },
    { 'x2', 'ScalingX2' },
    { 'interval', 'UpgradeInterval' },
    { 'offset', 'MaterialTextOffset' },
    { 'materialBase', 'MaterialCostBase' },
    { 'materialGrowth', 'MaterialCostGrowth' },
    { 'coinBase', 'CoinCostBase' },
    { 'coinGrowth', 'CoinCostGrowth' },
    { 'text', 'UpgradeText' },
}

-- A trap box's tier times are seconds here and minutes in the template.
local SECONDS_PER_MINUTE = 60

local function one_row(table_name, fields, internal)
    local got = mw.ext.cargo.query(table_name, fields,
        { where = 'Item="' .. internal .. '"', limit = '1' })
    return got[1]
end

local function statue(internal)
    local row = one_row('StatueData', 'BonusPerLevel,Effect', internal)
    if row == nil then return nil end
    return '{{ItemStatueBonus|' .. (row.BonusPerLevel or '0') ..
        '|' .. (row.Effect or '') .. '}}'
end

local function golden_food(internal)
    local row = one_row('GoldenFoods', 'Amount,Effect', internal)
    if row == nil then return nil end
    return '{{ItemGoldenFoodBonus|' .. (row.Amount or '0') ..
        '|' .. (row.Effect or '') .. '}}'
end

local function stamp(internal)
    local wanted = { 'MaterialItem' }
    for _, pair in ipairs(STAMP) do wanted[#wanted + 1] = pair[2] end
    local row = one_row('StampData', table.concat(wanted, ','), internal)
    if row == nil then return nil end
    local out = { '{{ItemStampBonus' }
    for _, pair in ipairs(STAMP) do
        out[#out + 1] = '|' .. pair[1] .. '=' .. (row[pair[2]] or '')
    end
    -- The material by the name a reader knows it under.
    local material = row.MaterialItem or ''
    if material ~= '' then
        local got = mw.ext.cargo.query('ItemData', 'Name',
            { where = 'InternalName="' .. material .. '"', limit = '1' })
        if got[1] then material = got[1].Name end
    end
    out[#out + 1] = '|material=' .. material
    out[#out + 1] = '}}'
    return table.concat(out)
end

local function traps(internal)
    local rows = mw.ext.cargo.query('TrapBoxTiers', 'Time,QtyX,ExpX,ShinyX',
        {
            where = 'Item="' .. internal .. '"',
            orderBy = 'Ordering',
            limit = '100',
        })
    if #rows == 0 then return nil end
    local out = {
        '{| class="wikitable mw-collapsible sortable" id="Trap Efficiency"',
        '|+Trap Data',
        '!Time',
        '!Qty Multi',
        '!XP Multi',
        '!Shiny Multi',
        '!Qty Eff',
        '!XP Eff',
        '!Shiny Eff',
        '|-',
    }
    for _, row in ipairs(rows) do
        local minutes = (tonumber(row.Time) or 0) / SECONDS_PER_MINUTE
        local shiny = tonumber(row.ShinyX) or 0
        -- `shiny` is left off where it is zero, as the hand-written rows leave
        -- it off: `{{ItemTrapRow}}` draws the cell only when it is given, and a
        -- `0x` in a multiplier column reads as a trap that gives nothing.
        out[#out + 1] = '{{ItemTrapRow|minutes=' .. string.format('%g', minutes) ..
            '|qty=' .. (row.QtyX or '1') ..
            '|xp=' .. (row.ExpX or '1') ..
            (shiny ~= 0 and ('|shiny=' .. row.ShinyX) or '') .. '}}'
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

function p.render(frame)
    local given = frame.args[1] or frame.args.item or ''
    local one, problem = Lookup.one(given)
    if problem then return problem end
    local internal = one.InternalName
    -- Appended one at a time: an item is exactly one of these kinds, so a table
    -- literal would hold nils and `ipairs` stops at the first.
    local parts = {}
    for _, make in ipairs({ stamp, statue, golden_food, traps }) do
        local part = make(internal)
        if part ~= nil then parts[#parts + 1] = part end
    end
    if #parts == 0 then
        -- Silent. Most items have no section of their own.
        return ''
    end
    return frame:preprocess(table.concat(parts, '\n'))
end

return p
