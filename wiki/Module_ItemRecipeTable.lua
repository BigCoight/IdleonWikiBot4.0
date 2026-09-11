local p = {}

-- What `{{detrecipe}}` is given as its first argument: it computes
-- `(n/2)+5` pixels of left padding from it.
--
-- **Read off the hand-written pages, not chosen.** A nested recipe there walks
-- 3, 40, 80, 120, 160, 200, 240 -- so every level below the first is worth 40
-- and the top level is 3 rather than 0. Prehistoric Bracers goes six deep and
-- uses all seven.
local TOP = 3
local STEP = 40

local function padding(indent)
    if indent == 0 then return TOP end
    return indent * STEP
end

-- An apostrophe cannot reach a Cargo query: Cargo strips backslashes before
-- building SQL, so it ends the string and the query fails rather than missing.
-- `NameKey` is the name with them removed, and matching on it is why it exists.
local function nameKey(text)
    return (text:gsub("'", ''))
end

-- The one `ItemData` row this page is about, by the same rule the infobox uses.
local function item(given)
    local where
    if given and given ~= '' then
        where = 'InternalName="' .. given .. '"'
    else
        where = 'NameKey="' .. nameKey(mw.title.getCurrentTitle().text) .. '"'
    end
    return mw.ext.cargo.query('ItemData', 'InternalName,Name',
                              { where = where, limit = '2' })
end

local function number(text)
    if text == nil or text == '' then return '0' end
    return text
end

-- The leaves of the tree, summed per item, shallowest first.
--
-- **A leaf is a step no deeper step follows** -- the tree read as a list, which
-- is the same walk `Module:ItemBox` does to work out a craftable item's sell
-- price. It is what the raw materials actually come to.
--
-- **Shallowest first, because that is the order the hand-written pages use.**
-- The steps arrive depth-first, so taking the leaves as they come puts the
-- deepest ingredient at the top and an editor's table has it at the bottom.
--
-- **An item can be a leaf at two depths, and then the shallower one places
-- it.** Protectors Pride wants Distilled Water twice -- 15 for the ring it is
-- built from and 35 for the ring itself -- and the editors list the 50 among
-- the top-level ingredients, not among the deeper ones. Filing it by where it
-- was first seen puts it in the wrong group on 16 of 410 recipes; filing it by
-- its shallowest gets all 410.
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
    local found = item(given)
    if #found == 0 then
        return '<strong class="error">No ItemData row for ' ..
            (given ~= '' and given or mw.title.getCurrentTitle().text) ..
            '. Pass the internal name as the first argument.</strong>' ..
            '[[Category:Item pages with no data]]'
    end
    if #found > 1 then
        local names = {}
        for _, one in ipairs(found) do names[#names + 1] = one.InternalName end
        return '<strong class="error">' .. #found .. ' items are called ' ..
            mw.title.getCurrentTitle().text .. ': ' .. table.concat(names, ', ') ..
            '. Pass one as the first argument.</strong>' ..
            '[[Category:Item pages with no data]]'
    end
    local one = found[1]
    -- Joined to `ItemData` for the name: the steps hold internal names and
    -- `{{ItemDisplay}}` wants the name a reader knows. Checked on all 3,404
    -- steps: every one of them has an `ItemData` row, so an inner join drops
    -- nothing.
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
        -- Silent on purpose. Most items are not craftable and a page saying so
        -- on every one of them is noise; the sources table already says where
        -- the item does come from.
        return ''
    end
    local recipe = {}
    for _, step in ipairs(steps) do
        recipe[#recipe + 1] = '{{detrecipe|' ..
            padding(tonumber(step.Indent) or 0) .. '|' ..
            step.Name .. '|' .. number(step.Quantity) .. '}}'
    end
    local sum, order = totals(steps)
    local total = {}
    for _, name in ipairs(order) do
        total[#total + 1] = '{{detrecipe/totals|' .. name .. '|' ..
            string.format('%g', sum[name]) .. '}}'
    end
    return frame:preprocess(
        '{{detrecipe/tab\n|reci=\n' .. table.concat(recipe, '\n') ..
        '\n|tot=\n' .. table.concat(total, '\n') .. '\n}}')
end

return p
