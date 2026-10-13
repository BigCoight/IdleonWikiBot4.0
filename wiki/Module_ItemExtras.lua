-- Reads the kind-specific item data IdleonWikiBot publishes and puts it into
-- Cargo.
--
-- The data lives at Module:ItemExtras/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- Seven tables from one page. Each is an object hanging off an item -- a card's
-- own row, a stamp's curve, a statue's bonus, a fishing toolkit, a golden food,
-- a set membership, a trap box's tiers -- and Cargo has no nesting, so each
-- becomes a table rather than more columns on ItemData that are empty on nine
-- rows in ten.
--
-- p.store  emits every row of all seven. Data:ItemExtras calls this.
-- p.count  how many rows each block holds. For checking a run landed.

local data = mw.loadJsonData('Module:ItemExtras/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

-- Each block: the key it is under, the template that stores it, and the
-- parameters that template takes in the order it declares them. Named once so a
-- call cannot drift from its template by a typo in one arm.
local BLOCKS = {
    { key = 'sets', template = 'ItemSetStore',
      fields = { 'item', 'setName', 'slot', 'members', 'toolsNeeded',
                 'weaponsNeeded', 'bonus', 'effect' } },
    { key = 'cards', template = 'CardDataStore',
      fields = { 'item', 'cardId', 'monster', 'tierRequirement', 'effect',
                 'bonus', 'category', 'order', 'dropChance', 'dropSource' } },
    { key = 'stamps', template = 'StampDataStore',
      fields = { 'item', 'itemId', 'effectText', 'effectCode', 'scalingFunc',
                 'scalingX1', 'scalingX2', 'materialItem', 'materialCostBase',
                 'materialCostGrowth', 'coinCostBase', 'coinCostGrowth',
                 'upgradeInterval', 'materialTextOffset', 'overlevelSkill',
                 'upgradeText' } },
    { key = 'statues', template = 'StatueDataStore',
      fields = { 'item', 'statueName', 'effect', 'bonusPerLevel', 'dk' } },
    { key = 'toolkits', template = 'FishingToolkitStore',
      fields = { 'item', 'fishingExp', 'fishingPower', 'fishingSpeed',
                 'depth1', 'depth2', 'depth3', 'depth4' } },
    { key = 'goldenFoods', template = 'GoldenFoodStore',
      fields = { 'item', 'effect', 'amount' } },
    { key = 'trapBoxTiers', template = 'TrapBoxTierStore',
      fields = { 'item', 'ordering', 'time', 'qtyX', 'expX', 'shinyX' } },
}

-- 954 rows in all, the widest block being 16 fields. The preprocessor's limit
-- is around 3,000 rows at eleven fields and scales with the field count, so
-- this is nowhere near it and needs no slicing.
function p.store(frame)
    local out = {}
    for _, block in ipairs(BLOCKS) do
        for _, one in ipairs(data[block.key]) do
            local call = { '{{' .. block.template }
            for _, field in ipairs(block.fields) do
                call[#call + 1] = '|' .. field .. '='
                call[#call + 1] = value(one[field])
            end
            call[#call + 1] = '}}'
            out[#out + 1] = table.concat(call)
        end
    end
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- `#data.cards` is 0, not 273. mw.loadJsonData hands back a read-only proxy
-- table and the length operator is not implemented on it -- `ipairs` walks it
-- correctly, so the two disagree and only the count is wrong.
function p.count()
    local said = {}
    for _, block in ipairs(BLOCKS) do
        local found = 0
        for _ in ipairs(data[block.key]) do found = found + 1 end
        said[#said + 1] = block.key .. ' ' .. found
    end
    return table.concat(said, ', ')
end

return p