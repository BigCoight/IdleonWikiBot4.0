local p = {}

local Lookup = require('Module:ItemLookup')
local T = require('Module:GameTable')
local Notes = require('Module:Notes')

-- The row template, as the editors write it on an item page and as this
-- module draws every row through.
local ROW = 'ItemUsedInRow'
local Alchemy = mw.loadJsonData('Module:Alchemy/data.json')

-- The words the Type column uses, as `Module:Usedin` and `UsedinExtraData`
-- spell them.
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
    Glimbo = 'Glimbo Trade',
    AnvilPoint = 'Anvil Points',
}

-- Kinds whose `Reference` is an item's internal name, joined to `ItemData`
-- before a reader sees it.
local BY_ITEM = { Recipe = true, Refinery = true }

-- Where a vial is written up, and the picture the editors' vial rows use.
local VIAL_PAGE = 'Alchemy/Vials'
local VIAL_ICON = 'Vial-level-1'

-- A vial takes its item at every level up to the last, so its quantity is the
-- sum of the Required Material column of the Vial Upgrades table: the last
-- level's running total. Walked with `ipairs`: `#` on a `mw.loadJsonData`
-- table is 0.
local VIAL_TOTAL = (function()
    local last
    for _, level in ipairs(Alchemy.vialLevels or {}) do last = level end
    return last and string.format('%.0f', last.totalMaterial) or nil
end)()

-- A Salt Lick upgrade takes its item at every level, so its quantity is the
-- upgrade's total cost, from `Module:SaltLick/data.json` by the game's text.
local SALT_LICK = (function()
    local by_text = {}
    for _, one in ipairs(mw.loadJsonData('Module:SaltLick/data.json').upgrades) do by_text[one.text] = one end
    return by_text
end)()

-- Each cauldron's page, and the colour its bubble pictures
-- (<Colour>Bubble<number>.png) are named after, as `Module:Alchemy` draws them.
local CAULDRON_PAGE = 'Alchemy/'
local COLOURS = { ['Power Cauldron'] = 'Orange', ['Quicc Cauldron'] = 'Green',
    ['High-IQ Cauldron'] = 'Purple', ['Kazam Cauldron'] = 'Yellow' }

--- The bubble a `Cauldron: NAME` reference names, from `Module:Alchemy/data.json`.
local function bubble(cauldron, name)
    for _, one in ipairs(Alchemy.cauldrons[cauldron] or {}) do
        if one.name == name then return one end
    end
end

--- The game's upper-case name as the wiki titles it: `CANTEEN READ` is the
--- `Canteen Read` section of the vials page.
local function titled(text)
    return (mw.ustring.gsub(mw.ustring.lower(text), '%f[%w]%w', mw.ustring.upper))
end

-- Kinds whose `Reference` is already a page title.
local BY_NAME = { Building = true }

-- Where each group sits, following the order the hand-written table uses:
-- smithing, then stamps, then everything the editors wrote down, then quests.
local SMITHING, STAMPS, MIDDLE, QUESTS = 1, 2, 3, 99

-- What a quantity column says where there is no single number to give.
--
-- `{{Numdisplay}}` passes this and `Lots` through and calls anything else a bad
-- number.
local UNCOUNTED = '∞'

-- Kinds whose stored quantity is a base cost that grows with the level, not the
-- cost. A bubble wants more of an item at every level, so the base read as a
-- price is wrong. The number stays in `ItemUses.Quantity`.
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

-- Which picture an NPC has, `gif` or `png`, or nil for one that has neither.
-- Remembered per NPC: `file.exists` is an expensive parser call.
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
-- Mostly the same facts `ItemUses` holds, with an icon and a link to the
-- section that explains them, which supply the presentation for a matching
-- row. What it holds beyond them -- Bonus Levels, Smithing Points, Forging --
-- is drawn as written.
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
    -- The bonus a stamp gives, for the row's tooltip: StampData's text with the
    -- game's `{` taken out (Module:ItemRows).
    local bonus = {}
    for _, got in ipairs(require('Module:ItemRows').stampsUsing(one.Name or '')) do
        bonus[got.name] = got.bonus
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
        elseif row.Kind == 'Vial' and reference ~= '' then
            -- A vial links its section of the vials page, titled from the
            -- game's upper-case name, with the editors' vial icon. A vial with
            -- no section yet lands on the page.
            shown = titled(reference)
            label = '[[' .. VIAL_PAGE .. '#' .. shown .. '|' .. shown .. ']]'
            icon = VIAL_ICON
        elseif row.Kind == 'Bubble' then
            -- A bubble links its row on its cauldron's page, under the name
            -- that page gives it (`BUG]` is `Bug²`), with its picture.
            local cauldron, name = reference:match('^(.-): (.*)$')
            local found = cauldron and bubble(cauldron, name)
            if found then
                shown = (T.name(name):gsub('%]', '²'))
                label = '[[' .. CAULDRON_PAGE .. cauldron .. '#' .. shown .. '|' .. shown .. ']]'
                icon = (COLOURS[cauldron] or 'Orange') .. 'Bubble' ..
                    string.format('%.0f', found.number)
            end
        elseif (row.Kind == 'Jewel' or row.Kind == 'Chip') and reference ~= '' then
            -- A jewel or chip links its row on the Laboratory page, with the
            -- picture that page draws it with.
            label = '[[Laboratory#' .. reference .. '|' .. reference .. ']]'
            icon = (row.Kind == 'Jewel' and 'Console Jewel ' or 'Lab - ') .. reference
        elseif row.Kind == 'Glimbo' then
            label = "[[Glimbo's Swap Meet]]"
        elseif row.Kind == 'AnvilPoint' and reference ~= '' then
            -- The run of Anvil Points a monster drop buys, `first-last`.
            local first, last = reference:match('^(%d+)%-(%d+)$')
            label = '[[Smithing#Anvil Points|Points ' .. (first and (first .. '–' .. last) or reference) .. ']]'
        elseif row.Kind == 'SaltLick' then
            label, icon = '[[Salt Lick]]', 'Salt Lick'
        elseif row.Kind == 'PostOffice' and reference ~= '' then
            -- A company links its section of the Post Office page, with the
            -- delivery box its orders fill.
            label = '[[Post Office#' .. reference .. '|' .. reference .. ']]'
            icon = 'Empty Box'
        elseif row.Kind == 'Quest' then
            local who, what = reference:match('^(.-): (.*)$')
            if who then
                shown = what
                -- The NPC's idle animation, as the hand-written table shows it.
                -- It goes in the label rather than through `Icon`, because that
                -- parameter appends `.png` and an NPC is a `.gif`. An NPC with
                -- neither gets no picture rather than a broken one.
                local picture = quest_icon(who)
                label = (picture and ('[[File:' .. who .. '.' .. picture ..
                                      '|40px|link=]] ') or '') ..
                    '[[' .. who .. '#' .. what .. '|' .. what .. ']]'
            end
        end
        local kind = KIND[row.Kind] or row.Kind or ''
        -- The written row for the same thing, matched on the label both draw:
        -- `Power Cauldron: WYOMING BLOOD` meets `Wyoming Blood` after the
        -- colon.
        local plain = shown:match('^.*: (.*)$') or shown
        local mine = extra[mw.ustring.lower(plain)]
        local amount = quantity(row.Quantity, row.Kind)
        -- Cargo hands text back HTML-escaped (`Doesn&#039;t`).
        local upgrade = row.Kind == 'SaltLick' and SALT_LICK[mw.text.decode(reference)]
        local tip
        if upgrade then
            amount = string.format('%.0f', upgrade.totalCost)
            tip = T.text(upgrade.text, { ['{'] = T.perLevel(upgrade.perLevel) })
        end
        if row.Kind == 'Vial' and amount == UNCOUNTED and VIAL_TOTAL then
            amount = VIAL_TOTAL
        end
        if mine then
            seen[mine] = true
            label = '[[' .. mine.Source .. ']]'
            icon = mine.Icon or icon
            kind = mine.Type or kind
            -- Their number where the game gives none.
            if amount == UNCOUNTED and (mine.Amount or '') ~= '' then
                amount = mine.Amount
            end
            -- `Lots` is the hand-written table's word for this column's `∞`.
            if amount == 'Lots' then amount = UNCOUNTED end
        end
        local group = placed[row.Kind] or MIDDLE
        if row.Kind == 'Recipe' then group = SMITHING end
        if row.Kind == 'Quest' then group = QUESTS end
        add(group, shown, label, icon, amount, kind, tip)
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

    -- Entries an editor wrote on the item page itself, below {{ItemUsedIn}}:
    -- each {{ItemUsedInRow|...}} there is a card after the game's, in the
    -- order written. On its own the template draws nothing.
    local written = Notes.read(mw.title.getCurrentTitle().prefixedText, ROW).notes

    if #out == 0 and #written == 0 then
        -- Silent. Two items in three are used for nothing.
        return ''
    end
    table.sort(out, function(a, b)
        if a.group ~= b.group then return a.group < b.group end
        return a.sort < b.sort
    end)

    -- Each row as the editors' Template:ItemUsedInRow draws it.
    local drawn = {}
    for at, row in ipairs(out) do
        local cells = T.templateCells(frame, ROW, { row.label, row.amount, row.kind, drawn = '1',
            Icon = row.icon ~= '' and row.icon or nil, TooltipString = row.tip ~= '' and row.tip or nil })
        drawn[#drawn + 1] = { key = at, cells = { name = cells[1], quantity = cells[2], type = cells[3] } }
    end
    for at, call in ipairs(written) do
        local a = call.args
        local cells = T.templateCells(frame, ROW, { a[1] or '', a[2] or '', a[3] or '', drawn = '1',
            Icon = a.Icon, TooltipString = a.TooltipString })
        drawn[#drawn + 1] = { key = 'page' .. at, cells = { name = cells[1], quantity = cells[2], type = cells[3] } }
    end
    return T.draw(frame, { name = 'usedIn', title = 'name', class = 'wikitable sortable mw-collapsible',
        style = 'min-width:45%', caption = 'What ' .. name .. ' is used in', rows = drawn, columns = {
            { id = 'name', head = 'Name' }, { id = 'quantity', head = 'Quantity' }, { id = 'type', head = 'Type' } } })
end

return p