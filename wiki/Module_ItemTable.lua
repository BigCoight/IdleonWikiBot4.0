local p = {}

local T = require('Module:GameTable')
local Sources = require('Module:ItemSources')

-- Lists the items of a type, in two tables: what can be obtained and what
-- cannot. Called by {{ItemTable}}.
--
-- One table for every list the wiki keeps. The fourteen `InfoItem/*row`
-- templates it replaces differ only in which columns they draw, and a column is
-- drawn here when some item in the list has something to put in it. A list of
-- food has no Weapon Power column because no food has weapon power, and nothing
-- says so anywhere: the data does.

-- Every column a list can show, in the order they are drawn. `field` is the
-- `ItemData` column behind it; the ones without a field are built.
local COLUMNS = {
    { key = 'name',        label = 'Name' },
    { key = 'slab',        label = 'Slab #',      field = 'SlabOrder', asked_only = true },
    { key = 'image',       label = 'Image' },
    { key = 'type',        label = 'Type',        field = 'Type' },
    { key = 'class',       label = 'Class',       field = 'ItemClass' },
    { key = 'level',       label = 'Level',       field = 'LevelReqToEquip' },
    { key = 'set',         label = 'Set' },
    { key = 'speed',       label = 'Speed',       field = 'Speed' },
    { key = 'weaponpower', label = 'WP',          field = 'WeaponPower' },
    { key = 'defence',     label = 'Def',         field = 'Defence' },
    { key = 'str',         label = 'Str',         field = 'Strength' },
    { key = 'agi',         label = 'Agi',         field = 'Agility' },
    { key = 'wis',         label = 'Wis',         field = 'Wisdom' },
    { key = 'luck',        label = 'Luk',         field = 'Luck' },
    { key = 'reach',       label = 'Reach',       field = 'Reach' },
    { key = 'skill',       label = 'Skill',       field = 'Skill' },
    { key = 'skillpower',  label = 'Skill POW',   field = 'SkillPower' },
    { key = 'charge',      label = 'Max Charge',  field = 'MaxCharge' },
    { key = 'misc',        label = 'Misc',        field = 'Misc1' },
    { key = 'misc2',       label = 'Misc 2',      field = 'Misc2' },
    { key = 'upgrade',     label = 'Slots',       field = 'UpgradeSlotsLeft' },
    { key = 'rarity',      label = 'Rarity',      field = 'Rarity' },
    { key = 'tier',        label = 'Tier',        field = 'Tier' },
    { key = 'family',      label = 'Family',      field = 'Family' },
    { key = 'description', label = 'Description', field = 'Description' },
    { key = 'sellprice',   label = 'Sell Price',  field = 'SellPrice' },
    { key = 'source',      label = 'Source' },
    { key = 'chance',      label = 'Chance',      asked_only = true },
    { key = 'quantity',    label = 'Quantity',    asked_only = true },
}

-- What each column is on a card (Module:GameTable's role): the item's
-- description is the card's text; its special bonuses and its sources are
-- labelled fields like any stat, so an item with no description is its fields
-- alone. A drop chance is an item page's to show, so `chance` and `quantity`
-- are drawn only when `columns=` asks.
local ROLES = { misc = 'plain', misc2 = 'plain', description = 'long', source = 'plain' }

-- Columns a list always draws, however empty. A row with no name is not a row,
-- and a source column that disappears reads as an item with no source rather
-- than a list where nobody has one.
local ALWAYS = { name = true, image = true, source = true }

-- The tables a list is split into, in the order they are drawn. An item goes in
-- the first one it belongs to, and in `plain` if it belongs to none.
--
-- `dungeon` fills as far as the data allows: a dungeon shop is recorded, and a
-- dungeon-only item is not, because nothing in the game's tables gives one out.
-- Those fall to `none` until the bot has something to say about them.
local GROUPS = {
    { mark = 'plain',   suffix = '' },
    { mark = 'event',   suffix = ' &mdash; limited-time' },
    { mark = 'dungeon', suffix = ' &mdash; dungeon' },
    { mark = 'none',    suffix = ' &mdash; not obtainable' },
}

-- What a person may call a group in `groups=`, beside its own name. A page
-- already carrying a heading of its own should not have to know the word this
-- module happens to use.
local CALLED = {
    main = 'plain', normal = 'plain', obtainable = 'plain',
    limited = 'event', seasonal = 'event',
    unobtainable = 'none', missing = 'none',
}

-- What `sort=` may name, beside the column keys. A sort runs in the query, so
-- it can order by a column the list does not draw.
local SORT_ALSO = { name = 'Name', internal = 'InternalName', order = 'Ordering' }

-- The game's own sentinel for a row that is not an item. Three carry it, and
-- their `Type` falls through to the first one in the list.
local NOT_AN_ITEM = 'NothingERROR'

-- How many items one list may hold.
local MOST = '500'

local function blank(value)
    return value == nil or value == '' or value == '0'
end

--- Which columns have anything to show, in the order `COLUMNS` gives them.
--
-- `hidden` wins over everything: a column named there is left out however full
-- it is, and even where it is one a list always draws.
local function filled(rows, asked, hidden)
    local out = {}
    for _, column in ipairs(COLUMNS) do
      if hidden == nil or not hidden[column.key] then
        local keep = ALWAYS[column.key]
        if asked ~= nil then
            -- `columns=` says which columns the list draws. The ones it does
            -- not name stay out, however full they are.
            keep = keep or asked[column.key] or false
        elseif not keep and not column.asked_only then
            for _, row in ipairs(rows) do
                if not blank(row[column.key]) then
                    keep = true
                    break
                end
            end
        end
        if keep then out[#out + 1] = column end
      end
    end
    return out
end

--- The columns `hidecolumn=` names, by key.
--
-- Returns the set, or nil and the name it did not know. A column is named by
-- its key or by the label it draws, so `weaponpower` and `WP` both work.
local function hiding(said)
    local known = {}
    for _, column in ipairs(COLUMNS) do
        known[column.key] = column.key
        known[mw.ustring.lower(column.label)] = column.key
    end
    local out = {}
    for one in mw.text.gsplit(said or '', ',') do
        one = mw.text.trim(one)
        if one ~= '' then
            local key = known[mw.ustring.lower(one)]
            if key == nil then return nil, one end
            out[key] = true
        end
    end
    return out
end

local function draw(frame, rows, columns, caption, collapsed)
    if #rows == 0 then return '' end
    local drawn, spec = {}, {}
    for _, column in ipairs(columns) do
        spec[#spec + 1] = { id = column.key, head = column.label, role = ROLES[column.key],
            align = (column.key ~= 'name' and column.key ~= 'image') and 'center' or nil }
    end
    for at, row in ipairs(rows) do
        local cells = {}
        for _, column in ipairs(columns) do
            local said = row[column.key] or ''
            if column.key == 'sellprice' then
                -- The hidden figure sorts the column; the coins show it.
                said = blank(said) and '' or
                    ('<span style="display:none">' .. said .. '</span>{{Coindisplay|' .. said .. '}}')
            end
            cells[column.key] = said
        end
        drawn[#drawn + 1] = { key = row.name or at, cells = cells }
    end
    -- A card per item at every width; an item with no description is its fields alone.
    return T.draw(frame, { name = 'items', form = 'upgrade', title = 'name', caption = caption, rows = drawn, columns = spec,
        class = 'wikitable sortable' .. (collapsed and ' mw-collapsible mw-collapsed' or '') })
end

--- What to order the query by, from `sort=`.
--
-- Returns the clause, or nil and the name it did not know. A sort is a column
-- key, optionally followed by `desc`, and several are separated by commas:
-- `sort=type, level desc`. Name breaks a tie, so a list never comes back in
-- whatever order the database held it in.
local function ordering(said)
    local fields = { name = 'Name' }
    for _, column in ipairs(COLUMNS) do
        if column.field then fields[column.key] = column.field end
    end
    for key, field in pairs(SORT_ALSO) do fields[key] = field end

    local out = {}
    for one in mw.text.gsplit(said or '', ',') do
        one = mw.text.trim(one)
        if one ~= '' then
            local down = false
            local key = mw.ustring.lower(one)
            local bare, order = mw.ustring.match(key, '^(.-)%s+(%a+)$')
            if order == 'desc' or order == 'asc' then
                key, down = bare, order == 'desc'
            end
            local field = fields[key]
            if field == nil then return nil, one end
            out[#out + 1] = field .. (down and ' DESC' or '')
        end
    end
    if #out == 0 then return 'Name' end
    out[#out + 1] = 'Name'
    return table.concat(out, ',')
end

--- The list.
--
-- @param type one or more `ItemData.Type` values, separated by commas
-- @param where an extra condition, for a list a type alone does not describe
-- @param columns the columns to draw, if the data should not decide
-- @param caption what to call the tables
-- @param groups which of them to draw, by name; all of them if not said
-- @param merge draw the groups asked for as one table rather than several
-- @param sort which column to order by, `Name` if not said
-- @param hidecolumn columns to leave out, by name, whatever the data holds
-- @param collapsed anything non-empty starts the table folded away
function p.render(frame)
    local kinds = {}
    for one in mw.text.gsplit(frame.args.type or '', ',') do
        one = mw.text.trim(one)
        if one ~= '' then kinds[#kinds + 1] = '"' .. one .. '"' end
    end
    local where = { 'TypeGen != "' .. NOT_AN_ITEM .. '"' }
    if #kinds > 0 then
        where[#where + 1] = 'Type IN (' .. table.concat(kinds, ',') .. ')'
    end
    if (frame.args.where or '') ~= '' then
        where[#where + 1] = '(' .. frame.args.where .. ')'
    end

    local wanted = 'InternalName,Name'
    for _, column in ipairs(COLUMNS) do
        if column.field then wanted = wanted .. ',' .. column.field end
    end
    local by, unknown = ordering(frame.args.sort)
    if by == nil then
        return "'''Unknown sort column \"" .. unknown .. "\".'''"
    end

    local got = mw.ext.cargo.query('ItemData', wanted,
        { where = table.concat(where, ' AND '), orderBy = by, limit = MOST })
    if #got == 0 then
        return "''No item matches.''"
    end

    -- One query for the sets, rather than a join: an item in no set has no row
    -- and a join would drop it from its own list.
    local names = {}
    for _, one in ipairs(got) do names[#names + 1] = '"' .. one.InternalName .. '"' end
    local sets = {}
    for _, one in ipairs(mw.ext.cargo.query('ItemSets', 'Item,SetName',
        { where = 'Item IN (' .. table.concat(names, ',') .. ')', limit = '5000' })) do
        if (one.SetName or '') ~= '' then sets[one.Item] = one.SetName end
    end

    local asking = {}
    for _, one in ipairs(got) do
        asking[#asking + 1] = { internal = one.InternalName, name = one.Name or '' }
    end
    local said, known, seasonal, dungeon, rate = Sources.bulk(asking)

    local hidden, unknown_column = hiding(frame.args.hidecolumn)
    if hidden == nil then
        return "'''Unknown column \"" .. unknown_column .. "\".'''"
    end
    local collapsed = not blank(frame.args.collapsed)

    local asked = nil
    if (frame.args.columns or '') ~= '' then
        asked = {}
        for one in mw.text.gsplit(frame.args.columns, ',') do
            asked[mw.text.trim(one)] = true
        end
    end

    -- Which tables to draw. A page wanting one under its own heading asks for
    -- it by name, and gets the caption it gave rather than a suffixed one.
    local wanted_groups, how_many = {}, 0
    for one in mw.text.gsplit(frame.args.groups or '', ',') do
        one = mw.ustring.lower(mw.text.trim(one))
        if one ~= '' then
            wanted_groups[CALLED[one] or one] = true
            how_many = how_many + 1
        end
    end
    if how_many == 0 then wanted_groups = nil end

    local kept = {}
    for _, group in ipairs(GROUPS) do kept[group.mark] = {} end
    -- The rows again, in the order the query gave them rather than by group.
    -- `merge` draws from this, so one table sorts as one list.
    local ordered = {}
    for _, one in ipairs(got) do
        local name = one.Name or ''
        local row = {
            name = '[[' .. name .. ']]',
            image = '[[File:' .. name .. '.png|40px|link=' .. name .. ']]',
            set = sets[one.InternalName] and
                ('[[Equipment Sets#' .. sets[one.InternalName] .. '|' ..
                 sets[one.InternalName] .. ']]') or '',
            source = said[one.InternalName] or '',
            chance = (rate[one.InternalName] or {}).chance or '',
            quantity = (rate[one.InternalName] or {}).quantity or '',
        }
        for _, column in ipairs(COLUMNS) do
            if column.field then row[column.key] = one[column.field] or '' end
        end
        local put = 'plain'
        if not known[one.InternalName] then
            put = 'none'
        elseif seasonal[one.InternalName] then
            put = 'event'
        elseif dungeon[one.InternalName] then
            put = 'dungeon'
        end
        row._group = put
        table.insert(kept[put], row)
        ordered[#ordered + 1] = row
    end

    local caption = frame.args.caption
    if caption == nil or caption == '' then caption = 'Items' end
    local parts = {}

    -- `merge` puts every group asked for in one table, sorted as one list: a
    -- merged table is one table, so an event item sits between the two plain
    -- items it belongs between rather than after every one of them. The columns
    -- are chosen across all the groups together, so the rows line up rather
    -- than each group picking its own.
    if not blank(frame.args.merge) then
        local together = {}
        for _, row in ipairs(ordered) do
            if wanted_groups == nil or wanted_groups[row._group] then
                together[#together + 1] = row
            end
        end
        if #together == 0 then return "''No item matches.''" end
        return frame:preprocess(
            draw(frame, together, filled(together, asked, hidden), caption, collapsed))
    end

    for _, group in ipairs(GROUPS) do
        local rows = kept[group.mark]
        local asked_for = wanted_groups == nil or wanted_groups[group.mark]
        if #rows > 0 and asked_for then
            -- One group asked for by name is a table a heading already
            -- introduces, so it keeps the caption it was given.
            local said = (how_many == 1) and caption or (caption .. group.suffix)
            parts[#parts + 1] =
                draw(frame, rows, filled(rows, asked, hidden), said, collapsed)
        end
    end
    if #parts == 0 and wanted_groups ~= nil then
        return "''No item matches.''"
    end
    return frame:preprocess(table.concat(parts, '\n\n'))
end

return p
