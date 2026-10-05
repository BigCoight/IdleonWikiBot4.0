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
}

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
    local wanted = { 'MaterialItem', 'EffectText' }
    for _, pair in ipairs(STAMP) do wanted[#wanted + 1] = pair[2] end
    local row = one_row('StampData', table.concat(wanted, ','), internal)
    if row == nil then return nil end
    local out = { '{{ItemStampBonus' }
    for _, pair in ipairs(STAMP) do
        out[#out + 1] = '|' .. pair[1] .. '=' .. (row[pair[2]] or '')
    end
    -- The bonus line the stamp window leads with, as the template takes
    -- it: `+{% Card Drop Rate` is `{}% Card Drop Rate`, the template
    -- writing the `+`. The game's other line, `UpgradeText`, is drawn
    -- only beside the over-level, and names a different stat on Gold
    -- Ball Stamp and Hermes Stamp.
    local text = (row.EffectText or ''):gsub('^%+', '', 1)
    text = text:gsub('{', '{}', 1)
    out[#out + 1] = '|text=' .. text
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

-- A trap's table: every box type it can choose, from Module:Trapping.
local function traps(internal)
    return require('Module:Trapping').forItem(internal)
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