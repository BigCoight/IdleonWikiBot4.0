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

-- An item is in the Slab when it has a `SlabOrder` at all.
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

--- The one row a name stands for, or nil. Nothing is printed on a miss.
--
-- For a template drawing some other item than the page's own, such as a
-- tooltip. A shared name is settled by the Slab, as `p.one` settles a title.
-- A title carrying a qualifier, `Snowman (Premium Helmet)`, is tried without
-- it and settled by the qualifier naming the item's type.
--
-- @param name the item's display name, or its page title
-- @param tables the tables to query, `ItemData` first
-- @param fields the columns to select; `ItemData.SlabOrder` and
--        `ItemData.Type` are added as `SlabOrder` and `Type`
-- @param join the join, for more than one table
function p.named(name, tables, fields, join)
    name = mw.text.trim(name or '')
    if name == '' then return nil end
    local columns = 'ItemData.SlabOrder=SlabOrder,ItemData.Type=Type'
    if fields and fields ~= '' then columns = columns .. ',' .. fields end

    local function query(said)
        return mw.ext.cargo.query(tables, columns, {
            where = 'ItemData.NameKey="' .. nameKey(said) .. '"',
            join = join,
            limit = ROOM,
        })
    end

    local function settle(found, kind)
        if #found == 1 then return found[1] end
        local kept = {}
        for _, one in ipairs(found) do
            local fits = kind == nil or
                mw.ustring.lower(one.Type or '') == mw.ustring.lower(kind)
            if fits and (kind ~= nil or in_slab(one)) then kept[#kept + 1] = one end
        end
        if #kept == 1 then return kept[1] end
        return nil
    end

    local found = query(name)
    if #found > 0 then return settle(found, nil) end
    local bare, kind = mw.ustring.match(name, '^(.-)%s*%((.-)%)$')
    if bare == nil then return nil end
    return settle(query(bare), kind)
end

-- A card's row in the bot's CardData, by the card's shown name, for the
-- infoboxes of the pages that drop it (InfoDungeonEnemy, SkillNode).
local function card_row(name)
    name = mw.text.trim(name or '')
    if name == '' then return nil end
    local rows = mw.ext.cargo.query('CardData,ItemData',
        'CardData.Effect=Effect,CardData.Bonus=Bonus,CardData.Category=Category,'
            .. 'CardData.DropChance=DropChance',
        { join = 'CardData.Item=ItemData.InternalName',
          where = 'ItemData.NameKey="' .. nameKey(name) .. '"', limit = '1' })
    return rows[1]
end

--- One field of a card (`DropChance`, `Category`, `Effect`), or '' where the
--- card or the field is missing. The effect drops the game's `{`, as the item
--- infobox shows it.
function p.card(frame)
    local row = card_row(frame.args[1])
    local field = mw.text.trim(frame.args[2] or '')
    if not row or not row[field] or row[field] == '' then return '' end
    if field == 'Effect' then return (row.Effect:gsub('{', '')) end
    return row[field]
end

--- The card's bonus at its base and at each star (2 to 5 times the base).
function p.cardStars(frame)
    local row = card_row(frame.args[1])
    local base = row and tonumber(row.Bonus)
    if not base then return '' end
    local head, cells = { 'Base' }, { tostring(base) }
    for star = 1, 4 do
        head[#head + 1] = '[[File:Star' .. star .. '.png|class=CardStar|link=]]'
        cells[#cells + 1] = tostring(base * (star + 1))
    end
    return '\n{| class="pi-horizontal-group"\n! ' .. table.concat(head, ' !! ')
        .. '\n|-\n| ' .. table.concat(cells, ' || ') .. '\n|}'
end

return p
