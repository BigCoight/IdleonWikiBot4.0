local p = {}

-- The words the Type column uses, taken from the wiki's own vocabulary rather
-- than invented: `Module:Usedin` calls a recipe `Smithing` and a quest
-- `Quests`, and `UsedinExtraData` -- the table editors fill by hand -- already
-- spells Post Office, Construction, Refining, Chip Repository Purchase, Jewel
-- Spinner Purchase and Alchemy Bubble.
local KIND = {
    Recipe = 'Smithing',
    Quest = 'Quests',
    Bubble = 'Alchemy Bubble',
    PostOffice = 'Post Office',
    Vial = 'Alchemy Vial',
    Refinery = 'Refining',
    Building = 'Construction',
    Jewel = 'Jewel Spinner Purchase',
    Chip = 'Chip Repository Purchase',
    SaltLick = 'Salt Lick',
    Stamp = 'Stamps',
    Prayer = '[[Worship#Prayers|Prayers]]',
}

-- Kinds whose `Reference` is an item's internal name and has to be joined to
-- `ItemData` before a reader sees it. **Measured**: 1,067 of 1,067 recipe rows
-- and 39 of 39 refinery rows resolve, and no other kind resolves at all.
-- Without this a refinery row reads `Refinery3` where it means Spontaneity
-- Salts.
local BY_ITEM = { Recipe = true, Refinery = true }

-- Kinds whose `Reference` is already a page title. `Building` names all 27 of
-- its constructions and nothing else names anything: a quest, a bubble, a vial,
-- the Post Office, the jeweller and the chip bench are pages on none of their
-- rows between them, so linking them would put red links on pages that have
-- never had one.
local BY_NAME = { Building = true }

local function nameKey(text)
    return (text:gsub("'", ''))
end

-- What goes in the Quantity cell.
--
-- **`Lots` where the game gives no number, because that is the wiki's own
-- word for it.** Not a phrase chosen here: `{{Numdisplay}}` special-cases the
-- literal string and passes it through unchanged, which is the escape hatch it
-- was built with, and an empty argument renders `<NIL>` instead.
--
-- The rows that need it are the ones whose cost grows with level and so has no
-- single value: a vial names what it is brewed from and never how many, all 86
-- of them, and a stamp's material and a prayer's soul are `base * growth **
-- level`. Publishing the base would be wrong at every level but the first.
local UNCOUNTED = 'Lots'

local function quantity(value)
    if value == nil then return UNCOUNTED end
    local text = tostring(value)
    if text == '' or text == '<NIL>' then return UNCOUNTED end
    return text
end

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
    local rows = mw.ext.cargo.query(
        'ItemUses', 'Kind,Reference,Quantity',
        {
            where = 'Item="' .. one.InternalName .. '"',
            orderBy = 'Ordering',
            limit = '500',
        })
    if #rows == 0 then
        -- Silent. Two items in three are used for nothing, and a line saying so
        -- on every one of them is noise.
        return ''
    end
    -- One query for every name this table needs, rather than one per row: a
    -- page with 40 recipe rows would otherwise make 40 round trips.
    local wanted, names = {}, {}
    for _, row in ipairs(rows) do
        if BY_ITEM[row.Kind] and (row.Reference or '') ~= '' then
            wanted[#wanted + 1] = 'InternalName="' .. row.Reference .. '"'
        end
    end
    if #wanted > 0 then
        local got = mw.ext.cargo.query('ItemData', 'InternalName,Name',
            { where = table.concat(wanted, ' OR '), limit = '500' })
        for _, got_one in ipairs(got) do
            names[got_one.InternalName] = got_one.Name
        end
    end

    -- Alphabetical within each kind, and the kinds in the order the data gives
    -- them -- which puts crafting first and quests last, as the hand-written
    -- tables do. `Ordering` is the order the bot found them in, which is no
    -- order to a reader.
    local group = {}
    for at, row in ipairs(rows) do
        if group[row.Kind] == nil then group[row.Kind] = at end
    end
    local shown = {}
    for at, row in ipairs(rows) do
        local reference = row.Reference or ''
        shown[at] = BY_ITEM[row.Kind] and (names[reference] or reference) or reference
    end
    local order = {}
    for at = 1, #rows do order[at] = at end
    table.sort(order, function(a, b)
        if rows[a].Kind ~= rows[b].Kind then
            return group[rows[a].Kind] < group[rows[b].Kind]
        end
        return shown[a] < shown[b]
    end)

    local out = {}
    for _, at in ipairs(order) do
        local row = rows[at]
        local reference = row.Reference or ''
        local label, icon = reference, ''
        if BY_ITEM[row.Kind] then
            local name = names[reference]
            if name then
                label = '[[' .. name .. ']]'
                icon = name
            end
        elseif BY_NAME[row.Kind] and reference ~= '' then
            label = '[[' .. reference .. ']]'
        elseif row.Kind == 'Quest' then
            -- Every one of the 216 quest rows is written `NPC: Quest`, and the
            -- NPC is the page -- the quest has none. Split, and it links the
            -- same section link the hand-written tables do.
            local who, what = reference:match('^(.-): (.*)$')
            if who then
                label = '[[' .. who .. '#' .. what .. '|' .. what .. ']]'
            end
        end
        -- `{{Usedin/row}}` draws it: the row template every hand-written
        -- used-in table already uses, so this renders as theirs does rather
        -- than as a copy of their markup kept in step.
        out[#out + 1] = '{{Usedin/row|1=' .. label ..
            '|2=' .. quantity(row.Quantity) ..
            '|3=' .. (KIND[row.Kind] or row.Kind or '') ..
            (icon ~= '' and ('|Icon=' .. icon) or '') .. '}}'
    end
    local header = "<table class='wikitable sortable mw-collapsible' " ..
        "style='min-width:45%'><caption class='nowrap'>What " ..
        (one.Name or mw.title.getCurrentTitle().text) ..
        " is used in</caption><tr><th>Name</th><th>Quantity</th>" ..
        "<th>Type</th></tr>"
    return frame:preprocess(header .. table.concat(out) .. '</table>')
end

return p
