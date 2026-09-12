local p = {}

local Lookup = require('Module:ItemLookup')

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
    Prayer = '[[Worship#Prayers|Prayers]]',
}

-- Kinds whose `Reference` is an item's internal name and has to be joined to
-- `ItemData` before a reader sees it. **Measured**: 1,067 of 1,067 recipe rows
-- and 39 of 39 refinery rows resolve, and no other kind resolves at all.
local BY_ITEM = { Recipe = true, Refinery = true }

-- Kinds whose `Reference` is already a page title. `Building` names all 27 of
-- its constructions and nothing else names anything.
local BY_NAME = { Building = true }

-- Where each group sits, following the order the hand-written table uses:
-- smithing, then stamps, then everything the editors wrote down, then quests.
local SMITHING, STAMPS, MIDDLE, QUESTS = 1, 2, 3, 99

-- What a quantity column says where there is no single number to give.
--
-- `{{Numdisplay}}` renders `<BAD NUMBER>` for anything it cannot parse, and
-- passes through exactly two literals: `Lots`, which the hand-written rows have
-- always used, and this one, which was added beside it.
local UNCOUNTED = '∞'

-- Kinds whose stored quantity is a **base cost that grows with the level**, not
-- the cost. Publishing the base as though it were the price is the one way this
-- column can mislead: a bubble wants more of an item at every level, and `10`
-- reads as the whole of it.
--
-- **Which kinds, read off the wiki rather than guessed.** `UsedinExtraData` is
-- unanimous per type: Alchemy Bubble says `Lots` on all 162 rows, Post Office on
-- all 118, Refining on all 24, Prayers on all 19, and every other type writes a
-- number on every row -- Construction 58, Vials 84, Chips 22, Jewels 21. The
-- salt lick is not in their table and the game's own column is named
-- `base_cost`, which settles it the same way.
--
-- **The number stays in the data.** `ItemUses.Quantity` is what the game says
-- and a page that wants the base can still ask; this is the reading of it.
local SCALES = {
    Bubble = true, PostOffice = true, Refinery = true,
    SaltLick = true, Prayer = true,
}

local function quantity(value, kind)
    if SCALES[kind] then return UNCOUNTED end
    if value == nil then return UNCOUNTED end
    local text = tostring(value)
    if text == '' or text == '<NIL>' then return UNCOUNTED end
    return text
end

-- Which picture an NPC has, or nil for the two that have none.
--
-- `mw.title(...).file.exists` is an expensive parser call and a page is allowed
-- 100, so the answer is remembered: a page has one or two quest rows and the
-- same NPC can give several of them.
local KNOWN = {}

local function quest_icon(who)
    if KNOWN[who] ~= nil then
        return KNOWN[who] or nil
    end
    local answer = false
    for _, ext in ipairs({ 'gif', 'png' }) do
        local file = mw.title.makeTitle('File', who .. '.' .. ext)
        if file and file.file and file.file.exists then
            answer = ext
            break
        end
    end
    KNOWN[who] = answer
    return answer or nil
end

-- An apostrophe cannot reach a Cargo query: Cargo strips backslashes before
-- building SQL, so the string ends early and the query fails rather than
-- missing. `LIKE` with `_` matches any one character, which finds the row and
-- cannot plausibly match a different item.
local function likeness(text)
    return (text:gsub("'", '_'))
end

-- `Source` holds the inside of a link, `Page#Section|Label`, so the label is
-- whatever follows the last pipe.
local function label_of(source)
    local after = source:match('|([^|]*)$')
    return after or source
end

--- Every hand-written row for this item, by the label it shows and in order.
--
-- **`UsedinExtraData` is mostly this table's own facts with a picture on
-- them.** For Fly it holds five rows -- the Post Office, the chip, the bubble,
-- the refinery, the vial -- which are the five `ItemUses` already has, written
-- out with an icon and a link to the section that explains them. Measured
-- across the wiki: 369 item-and-kind pairs appear in both and 363 hold the same
-- number of rows, so pairing them up adds presentation and claims nothing new.
--
-- What it holds beyond that is real and is drawn as written: Bonus Levels,
-- Smithing Points, Forging and one Secret, 73 rows no table of the game's
-- describes.
local function hand_written(name)
    local rows = mw.ext.cargo.query('UsedinExtraData', 'Icon,Source,Amount,Type',
        { where = 'Item LIKE "' .. likeness(name) .. '"', limit = '100' })
    local by_label = {}
    for _, one in ipairs(rows) do
        by_label[mw.ustring.lower(label_of(one.Source or ''))] = one
    end
    return by_label, rows
end

function p.render(frame)
    local given = frame.args[1] or frame.args.item or ''
    local one, problem = Lookup.one(given)
    if problem then return problem end

    local rows = mw.ext.cargo.query(
        'ItemUses', 'Kind,Reference,Quantity',
        {
            where = 'Item="' .. one.InternalName .. '"',
            orderBy = 'Ordering',
            limit = '500',
        })
    -- A stamp's material is a cost like any other, and `StampData` already
    -- says which item each stamp is upgraded with. Read here rather than folded
    -- into `ItemUses`: the repository that knows it is core to the item sweep,
    -- which may carry no route verdict, and this needs no verdict to ask.
    local stamps = mw.ext.cargo.query('StampData,ItemData', 'ItemData.Name=Name',
        {
            join = 'StampData.Item=ItemData.InternalName',
            where = 'StampData.MaterialItem="' .. one.InternalName .. '"',
            limit = '200',
        })
    -- The bonus a stamp gives, for the row's tooltip. Read from the wiki's own
    -- `Stamps` table, which is where `Module:Usedin` reads it and where it is
    -- already written out in words -- `StampData.EffectText` still carries the
    -- game's `{` and would need a level to fill it in.
    local bonus = {}
    for _, got in ipairs(mw.ext.cargo.query('Stamps', '_pageName=Page,Bonus',
        { where = 'Material="' .. likeness(one.Name or '') .. '"', limit = '200' })) do
        bonus[got.Page] = got.Bonus
    end

    local name = one.Name or mw.title.getCurrentTitle().subpageText
    local extra, extra_order = hand_written(name)

    -- One query for every item name this table needs, rather than one per row.
    local wanted, names = {}, {}
    for _, row in ipairs(rows) do
        if BY_ITEM[row.Kind] and (row.Reference or '') ~= '' then
            wanted[#wanted + 1] = 'InternalName="' .. row.Reference .. '"'
        end
    end
    if #wanted > 0 then
        local got = mw.ext.cargo.query('ItemData', 'InternalName,Name',
            { where = table.concat(wanted, ' OR '), limit = '500' })
        for _, got_one in ipairs(got) do names[got_one.InternalName] = got_one.Name end
    end

    local out, seen, placed, next_band = {}, {}, {}, MIDDLE
    local function add(group, sort, label, icon, amount, kind, tip)
        out[#out + 1] = { group = group, sort = mw.ustring.lower(sort or ''),
                          label = label, icon = icon or '',
                          amount = amount, kind = kind, tip = tip or '' }
    end
    -- Each kind keeps its own band, in the order the data gives them, so the
    -- table groups the way the hand-written one does instead of running the
    -- bubbles and the chips together alphabetically.
    for _, row in ipairs(rows) do
        if placed[row.Kind] == nil then
            placed[row.Kind] = next_band
            next_band = next_band + 1
        end
    end

    for _, row in ipairs(rows) do
        local reference = row.Reference or ''
        local shown, label, icon = reference, reference, ''
        if BY_ITEM[row.Kind] then
            shown = names[reference] or reference
            label, icon = '[[' .. shown .. ']]', shown
        elseif BY_NAME[row.Kind] and reference ~= '' then
            label = '[[' .. reference .. ']]'
        elseif row.Kind == 'Quest' then
            local who, what = reference:match('^(.-): (.*)$')
            if who then
                shown = what
                -- The NPC's idle animation, as the hand-written table shows it.
                -- It goes in the label rather than through `Icon`, because that
                -- parameter appends `.png` and an NPC is a `.gif`: 59 of the 61
                -- quest-giving NPCs have one. The two that do not -- Dog Bone
                -- has only a `.png`, Wavey Wayne has neither -- get no picture
                -- rather than a broken one.
                local picture = quest_icon(who)
                label = (picture and ('[[File:' .. who .. '.' .. picture ..
                                      '|40px|link=]] ') or '') ..
                    '[[' .. who .. '#' .. what .. '|' .. what .. ']]'
            end
        end
        local kind = KIND[row.Kind] or row.Kind or ''
        -- The hand-written row for the same thing, found by the label both
        -- draw: ours says `Power Cauldron: WYOMING BLOOD` and theirs
        -- `Wyoming Blood`, and the part after the colon is the half that
        -- matches.
        local plain = shown:match('^.*: (.*)$') or shown
        local mine = extra[mw.ustring.lower(plain)]
        local amount = quantity(row.Quantity, row.Kind)
        if mine then
            seen[mine] = true
            label = '[[' .. mine.Source .. ']]'
            icon = mine.Icon or icon
            kind = mine.Type or kind
            -- Their number where the game gives none. A vial says what it is
            -- brewed from and never how many, and an editor has counted it.
            if amount == UNCOUNTED and (mine.Amount or '') ~= '' then
                amount = mine.Amount
            end
            -- `Lots` is the hand-written table's word for this column's `∞`.
            if amount == 'Lots' then amount = UNCOUNTED end
        end
        local group = placed[row.Kind] or MIDDLE
        if row.Kind == 'Recipe' then group = SMITHING end
        if row.Kind == 'Quest' then group = QUESTS end
        add(group, shown, label, icon, amount, kind)
    end

    for _, stamp in ipairs(stamps) do
        add(STAMPS, stamp.Name, '[[' .. stamp.Name .. ']]', stamp.Name,
            UNCOUNTED, 'Stamps', bonus[stamp.Name])
    end

    for _, mine in ipairs(extra_order) do
        if not seen[mine] then
            local amount = mine.Amount or ''
            if amount == '' or amount == 'Lots' then amount = UNCOUNTED end
            add(next_band, label_of(mine.Source or ''), '[[' .. mine.Source .. ']]',
                mine.Icon, amount, mine.Type or '')
        end
    end

    if #out == 0 then
        -- Silent. Two items in three are used for nothing.
        return ''
    end
    table.sort(out, function(a, b)
        if a.group ~= b.group then return a.group < b.group end
        return a.sort < b.sort
    end)

    local drawn = {}
    for _, row in ipairs(out) do
        drawn[#drawn + 1] = '{{Usedin/row|1=' .. row.label ..
            '|2=' .. row.amount .. '|3=' .. row.kind ..
            (row.icon ~= '' and ('|Icon=' .. row.icon) or '') ..
            (row.tip ~= '' and ('|TooltipString=' .. row.tip) or '') .. '}}'
    end
    local header = "<table class='wikitable sortable mw-collapsible' " ..
        "style='min-width:45%'><caption class='nowrap'>What " .. name ..
        " is used in</caption><tr><th>Name</th><th>Quantity</th>" ..
        "<th>Type</th></tr>"
    return frame:preprocess(header .. table.concat(drawn) .. '</table>')
end

return p
