local p = {}

local Lookup = require('Module:ItemLookup')
local T = require('Module:GameTable')

-- What `{{ItemRecipeRow}}` is given as its first argument: it computes
-- `(n/2)+5` pixels of left padding from it.
--
-- The top level is 3 and every level below it is worth 40, as the hand-written
-- pages are numbered.
local TOP = 3
local STEP = 40

local function padding(indent)
    if indent == 0 then return TOP end
    return indent * STEP
end

local function number(text)
    if text == nil or text == '' then return '0' end
    return text
end

-- The leaves of the tree, summed per item, shallowest first.
--
-- A leaf is a step no deeper step follows -- the raw materials, the same walk
-- `Module:ItemBox` sums for a craftable item's sell price.
--
-- Shallowest first, as the hand-written pages order them: the steps arrive
-- depth-first, which would put the deepest ingredient at the top.
--
-- An item that is a leaf at two depths is placed by its shallowest. Protectors
-- Pride wants Distilled Water 15 deep and 35 at the top, and the 50 belongs
-- with the top-level ingredients.
local function totals(steps)
    local sum, depth, at, order = {}, {}, {}, {}
    for place, one in ipairs(steps) do
        local next_one = steps[place + 1]
        local deeper = next_one ~= nil and
            tonumber(next_one.Indent or 0) > tonumber(one.Indent or 0)
        if not deeper then
            local name = one.Name
            local indent = tonumber(one.Indent) or 0
            if sum[name] == nil then
                sum[name] = 0
                order[#order + 1] = name
            end
            if depth[name] == nil or indent < depth[name] then
                depth[name] = indent
                at[name] = place
            end
            sum[name] = sum[name] + (tonumber(one.Quantity) or 0)
        end
    end
    table.sort(order, function(a, b)
        if depth[a] ~= depth[b] then return depth[a] < depth[b] end
        return at[a] < at[b]
    end)
    return sum, order
end

function p.render(frame)
    local given = frame.args[1] or frame.args.item or ''
    local one, problem = Lookup.one(given)
    if problem then return problem end
    -- Joined to `ItemData` for the name: the steps hold internal names and
    -- `{{ItemDisplay}}` wants the name a reader knows. Every step has an
    -- `ItemData` row, so an inner join drops nothing.
    local steps = mw.ext.cargo.query(
        'ItemRecipeSteps,ItemData',
        'ItemRecipeSteps.Indent=Indent,ItemRecipeSteps.Quantity=Quantity,' ..
        'ItemData.Name=Name',
        {
            join = 'ItemRecipeSteps.Item=ItemData.InternalName',
            where = 'ItemRecipeSteps.Recipe="' .. one.InternalName .. '"',
            orderBy = 'ItemRecipeSteps.Ordering',
            limit = '500',
        })
    if #steps == 0 then
        -- Silent. Most items are not craftable, and the sources table above
        -- already says where the item comes from.
        return ''
    end
    local recipe = {}
    for _, step in ipairs(steps) do
        recipe[#recipe + 1] = '{{ItemRecipeRow|' ..
            padding(tonumber(step.Indent) or 0) .. '|' ..
            step.Name .. '|' .. number(step.Quantity) .. '}}'
    end
    local sum, order = totals(steps)
    local total = {}
    for _, name in ipairs(order) do
        total[#total + 1] = '{{ItemRecipeTotalRow|' .. name .. '|' ..
            string.format('%g', sum[name]) .. '}}'
    end
    -- What unlocks the recipe (Module:Anvil's Recipe From): the box's lead line.
    local from = require('Module:Anvil').recipeFrom(one.Name, true)
    -- A list of rows, each an `{{ItemRecipeRow}}` or `{{ItemRecipeTotalRow}}`.
    local function listed(rows)
        return '{| class="wikitable"\n! style="width:80%;"|Item\n! Qty\n|-\n' ..
            table.concat(rows, '\n') .. '\n|}'
    end
    -- One section box, Recipe (#Recipe), holding two tabs: the tree as the
    -- anvil asks for it (#Tree) and the raw materials it comes to (#Totals).
    -- As wide as its tables.
    return frame:preprocess(T.sectionStart({ id = 'Recipe', name = 'Recipe', class = 'gt-section-fit',
            lead = from ~= '' and { label = 'Recipe From', value = from } or nil }) ..
        T.tabs(frame, { tabs = {
            { name = 'Tree', body = listed(recipe) },
            { name = 'Totals', body = listed(total) },
        } }) .. T.sectionEnd())
end

return p