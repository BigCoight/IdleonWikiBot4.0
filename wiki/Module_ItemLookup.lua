local p = {}

-- Which item a page is about, for every template that draws one.
--
-- Shared rather than copied into each, because the rule below is a decision and
-- five copies of a decision drift.

-- An apostrophe cannot reach a Cargo query: Cargo strips backslashes before
-- building SQL, so it ends the string and the query fails rather than missing.
-- `NameKey` is the name with them removed, and matching on it is why it exists.
local function nameKey(text)
    return (text:gsub("'", ''))
end

-- Enough to hold every rival for a shared title. `Infinite Forge` is 23 gem
-- shop services at once, which is the widest.
local ROOM = '30'

-- `SlabOrder` is `0` on Copper Ore, and `0` is a place in the Slab like any
-- other. Comparing against the empty string rather than testing truthiness is
-- what keeps the first item in the game from reading as absent.
local function in_slab(row)
    return row.SlabOrder ~= nil and row.SlabOrder ~= ''
end

--- The one `ItemData` row a page is about.
--
-- @param given internal name, or '' to use the page's own title
-- @param fields extra columns to select, comma separated, or nil
-- @return the row, or nil and a message to print in its place
--
-- **A shared title is settled by the Slab.** 69 titles are shared by more than
-- one item, and in 63 of them exactly one rival is in the Slab; in the other
-- six none are, and in none are two. So an item page -- which exists because
-- its item is in the Slab -- always names exactly one Slab item, and the
-- template needs no argument to find it.
--
-- The rivals are trophy and nametag replicas, gem shop services, `REPLACE ME`
-- and the like: things that get no page of their own. Making every one of the
-- 63 pages pass an internal name would be asking an editor to disambiguate
-- against items the wiki does not write about.
function p.one(given, fields)
    local columns = 'InternalName,Name,SlabOrder'
    if fields and fields ~= '' then columns = columns .. ',' .. fields end
    -- The last segment of the title, not the whole of it. **No item's name
    -- holds a slash** -- checked on all 2,461 -- so on an item page this is the
    -- title and nothing changes. On `User:Someone/sandbox/Copper Ore` it is
    -- `Copper Ore`, which is what lets a draft of a page be written and read
    -- exactly as the page itself will be, with no argument the real page would
    -- not carry.
    local title = mw.title.getCurrentTitle().subpageText
    local where
    if given and given ~= '' then
        where = 'InternalName="' .. given .. '"'
    else
        where = 'NameKey="' .. nameKey(title) .. '"'
    end
    local found = mw.ext.cargo.query('ItemData', columns,
                                     { where = where, limit = ROOM })
    if #found == 0 then
        return nil, '<strong class="error">No ItemData row for ' ..
            (given ~= '' and given or title) ..
            '. Pass the internal name as the first argument.</strong>' ..
            '[[Category:Item pages with no data]]'
    end
    if #found == 1 then
        return found[1], nil
    end
    local slab = {}
    for _, one in ipairs(found) do
        if in_slab(one) then slab[#slab + 1] = one end
    end
    if #slab == 1 then
        return slab[1], nil
    end
    local names = {}
    for _, one in ipairs(found) do names[#names + 1] = one.InternalName end
    return nil, '<strong class="error">' .. #found .. ' items are called ' ..
        title .. ' and ' ..
        (#slab == 0 and 'none of them is in the Slab'
                    or (#slab .. ' of them are in the Slab')) ..
        ': ' .. table.concat(names, ', ') ..
        '. Pass one as the first argument.</strong>' ..
        '[[Category:Item pages with no data]]'
end

return p
