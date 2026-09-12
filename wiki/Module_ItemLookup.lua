local p = {}

-- Which item a page is about, for every template that draws one.
--
-- Shared by the five item templates rather than copied into each.

-- An apostrophe cannot reach a Cargo query: Cargo strips backslashes before
-- building SQL, so it ends the string and the query fails rather than missing.
-- `NameKey` is the name with them removed, and matching on it is why it exists.
local function nameKey(text)
    return (text:gsub("'", ''))
end

-- Enough to hold every rival for a shared title: `Infinite Forge` names 23 gem
-- shop services.
local ROOM = '30'

-- `SlabOrder` is `0` on the first item in the Slab, which is a place like any
-- other, so this compares against the empty string rather than testing
-- truthiness.
local function in_slab(row)
    return row.SlabOrder ~= nil and row.SlabOrder ~= ''
end

--- The one `ItemData` row a page is about.
--
-- @param given internal name, or '' to use the page's own title
-- @param fields extra columns to select, comma separated, or nil
-- @return the row, or nil and a message to print in its place
--
-- A shared title is settled by the Slab: an item page exists because its item
-- is in the Slab, and no title is shared by two Slab items. The rivals are
-- trophy and nametag replicas, gem shop services and the like, which get no
-- page.
function p.one(given, fields)
    local columns = 'InternalName,Name,SlabOrder'
    if fields and fields ~= '' then columns = columns .. ',' .. fields end
    -- The last segment of the title. No item's name holds a slash, so on an
    -- item page this is the title; on `User:Someone/sandbox/Copper Ore` it is
    -- `Copper Ore`, so a draft reads as the page will.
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
