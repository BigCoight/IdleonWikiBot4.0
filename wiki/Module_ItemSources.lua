local p = {}

local Lookup = require('Module:ItemLookup')

-- The label a reader sees for each `Kind`, from the bot's `SourceKind`
-- shortened to fit a cell.
local KIND = {
    Drop = 'Drop',
    Recipe = 'Smithing',
    AnvilProduce = 'Anvil production',
    Vendor = 'Shop',
    GemShop = 'Gem Shop',
    FlurboShop = 'Flurbo Shop',
    SkullShop = 'Skull Shop',
    WeeklyShop = "Weekly boss's shop",
    Bundle = 'Bundle',
    Refinery = 'Refinery',
    Quest = 'Quest reward',
    PostOffice = 'Post Office',
    TaskUnlock = 'Task unlock',
    Keychain = 'Keychain',
    Code = 'Game code',
    Custom = 'Other',
}

-- Kinds whose `SourceName` is reliably a page title, so the name may be linked
-- without being told which page it is.
--
-- A quest is not a page and its NPC is, which is why `Quest` links the
-- reference instead. A shop, the Post Office, a bundle and the refinery name
-- no page, so their names are drawn as words.
local LINKED = { Drop = true, TaskUnlock = true }

-- How many sources the infobox's one-line Source row names before it stops.
-- See `p.summary`.
local SUMMARY_MOST = 6

-- Where the infobox's Source row sends a reader for the rest. The tables below
-- are wrapped in it.
local ANCHOR = 'ItemSources'

-- What goes in a Source cell: a link where a page is known, and plain words
-- where none is.
--
-- `Page` is the only column that promises to be a page title, so it wins
-- wherever it is filled.
local function cell(one)
    local name = one.SourceName or ''
    -- A row an editor wrote carries its own link already.
    if one.Written then return name end
    local page = one.Page or ''
    if page ~= '' then
        return '[[' .. page .. '|' .. (name ~= '' and name or page) .. ']]'
    end
    if one.Kind == 'Quest' and (one.Reference or '') ~= '' then
        local npc = '[[' .. one.Reference .. ']]'
        return name ~= '' and (npc .. ' &mdash; ' .. name) or npc
    end
    if LINKED[one.Kind] and name ~= '' then
        return '[[' .. name .. ']]'
    end
    -- Empty. `NamedBy` says `Kind` where the kind is the whole answer -- a
    -- recipe's source is the anvil -- and `Unnamed` where nothing in the game
    -- spells one out. The Type column beside this one says what it is.
    return name ~= '' and name or '&mdash;'
end

local function number(text)
    if text == nil or text == '' then return '' end
    return text
end

-- An apostrophe cannot reach a Cargo query: Cargo strips backslashes before
-- building SQL, so the string ends early. `LIKE` with `_` matches any one
-- character, which finds the row and cannot plausibly match another item.
local function likeness(text)
    return (text:gsub("'", '_'))
end

-- The words of a label, lowercased, the short ones dropped. A written label is
-- free text and the read one is built from the game, so `Mining-Copper Vein`
-- has to meet `Mining Copper` on something other than the exact string.
local function words(text)
    local out = {}
    for word in mw.ustring.gmatch(mw.ustring.lower(text or ''), '[%a%d]+') do
        if mw.ustring.len(word) > 2 then out[word] = true end
    end
    return out
end

local function same_source(ours, theirs)
    local left, right = words(ours), words(theirs)
    local shared, only_left, only_right = 0, 0, 0
    for word in pairs(left) do
        if right[word] then shared = shared + 1 else only_left = only_left + 1 end
    end
    for word in pairs(right) do
        if not left[word] then only_right = only_right + 1 end
    end
    if shared == 0 then return false end
    -- One label saying everything the other does, or two words in common. A
    -- single shared word is `Gold Ore` against `Gold Chest`, which is not it.
    return only_left == 0 or only_right == 0 or shared >= 2
end

--- What an editor has written down about where this item comes from.
--
-- Sources the game's tables do not hold: Copper Ore's chest is read from the
-- game, and the vein it is mined from is written here.
--
-- `ExtraSourceData` until `WrittenSourceData` is built. Cargo throws on a
-- table that is declared and not created, which takes the whole module with
-- it, so the switch waits for Special:RecreateCargoData/ItemWrittenSourceStore
-- and for the item pages to carry their calls.
local function written(name)
    local rows = mw.ext.cargo.query('ExtraSourceData',
        'Source,Link,SpecialText,Category',
        { where = 'Item LIKE "' .. likeness(name) .. '"', limit = '200' })
    local out = {}
    for _, row in ipairs(rows) do
        -- An unsubstituted parameter belongs to no item.
        if (row.Source or '') ~= ''
                and not mw.ustring.find(row.Source, '{{{', 1, true) then
            out[#out + 1] = row
        end
    end
    return out
end

-- One written row as a cell: the link, and the blurb after it where there is
-- one. `None` is how the template spells an empty optional.
local function written_cell(row)
    local link = (row.Link or '') ~= '' and row.Link or row.Source
    local cell = '[[' .. link .. ']]'
    local blurb = row.SpecialText or ''
    if blurb ~= '' and blurb ~= 'None' then
        cell = cell .. ' (' .. blurb .. ')'
    end
    return cell
end

local function written_kind(row)
    local category = row.Category or ''
    if category ~= '' and category ~= 'None' then return category end
    return 'Noted by an editor'
end

-- The drop table, built out of the wiki's own row template.
--
-- `{{ItemDropRow}}` draws it, taking source, chance and quantity positionally.
local function drops(rows, name)
    if #rows == 0 then return '' end
    local out = { '{{ItemDropHead|Detailed Drop Details for ' .. name .. '}}' }
    for _, one in ipairs(rows) do
        out[#out + 1] = '{{ItemDropRow|' .. cell(one) .. '|' ..
            number(one.Chance) .. '|' .. number(one.Quantity) .. '}}'
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

-- Everything that is not a drop, which is everything with no chance attached:
-- a quest reward is given, not rolled for, and a shop sells what it sells.
-- `{{ItemDropRow}}` has a Chance column and cannot hold these.
local function others(rows, name, hand)
    hand = hand or {}
    if #rows == 0 and #hand == 0 then return '' end
    local out = {
        '{|class="wikitable sortable mw-collapsible mw-collapsed" style="width:45%"',
        '|+ Other Sources for ' .. name,
        '! Source !! Type !! Quantity',
    }
    for _, one in ipairs(rows) do
        local qty = number(one.Quantity)
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. cell(one)
        out[#out + 1] = '|' .. (KIND[one.Kind] or one.Kind or '')
        out[#out + 1] = '|style="text-align:center;"|' ..
            (qty ~= '' and qty or '&mdash;')
    end
    for _, said in ipairs(hand) do
        out[#out + 1] = '|-'
        out[#out + 1] = '|' .. written_cell(said)
        out[#out + 1] = '|' .. written_kind(said)
        out[#out + 1] = '|style="text-align:center;"|&mdash;'
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

--- The same sources, joined into the one line an infobox has room for.
--
-- Built from the same rows as the tables below the box, so the two cannot
-- disagree. Each source once, in the order the item lists them, drops first.
-- A name nothing can link is still drawn: the row is a summary and the rates
-- are in the table underneath.
--
-- @param internal the item's internal name
-- @param name the item's display name, for the written rows
-- @return wikitext, or '' where nothing gives the item out
function p.summary(internal, name)
    local rows = mw.ext.cargo.query('ItemSourceData',
        'Kind,Reference,SourceName,Page,Chance',
        { where = 'Item="' .. internal .. '"', orderBy = 'Ordering', limit = '500' })
    local hand = written(name or '')
    local out, seen = {}, {}
    local function put(text)
        if text ~= '' and text ~= '&mdash;' and not seen[text] then
            seen[text] = true
            out[#out + 1] = text
        end
    end
    for _, row in ipairs(rows) do
        local mine = nil
        for _, said in ipairs(hand) do
            if same_source(row.SourceName or '',
                           (said.Source or '') .. ' ' .. (said.SpecialText or '')) then
                mine = said
                break
            end
        end
        if mine ~= nil then
            seen[mine] = true
            put(written_cell(mine))
        else
            local said = cell(row)
            -- A row with no name is not nothing: the kind is the whole answer,
            -- and a craftable item whose only source is the anvil would
            -- otherwise have no Source row at all.
            if said == '&mdash;' then
                said = KIND[row.Kind] or row.Kind or ''
            elseif row.Kind == 'Quest' and (row.Reference or '') ~= '' then
                -- The NPC alone. The quest's own name is worth a cell in the
                -- table below and too long for a row that lists six sources.
                said = '[[' .. row.Reference .. ']]'
            end
            put(said)
        end
    end
    for _, said in ipairs(hand) do
        if not seen[said] then put(written_cell(said)) end
    end
    -- Capped: an item can have 224 sources and the row is one line. The
    -- overflow links the tables on the same page, which hold all of them with
    -- their rates. Not capped to hide a single source.
    if #out > SUMMARY_MOST + 1 then
        local all = #out
        while #out > SUMMARY_MOST do table.remove(out) end
        out[#out + 1] = '[[#' .. ANCHOR .. '|all ' .. all .. ' sources]]'
    end
    return table.concat(out, ', ')
end

function p.render(frame)
    local given = frame.args[1] or frame.args.item or ''
    local one, problem = Lookup.one(given)
    if problem then return problem end
    local rows = mw.ext.cargo.query(
        'ItemSourceData',
        'Kind,Reference,SourceName,Page,Quantity,Chance,NamedBy',
        {
            where = 'Item="' .. one.InternalName .. '"',
            orderBy = 'Ordering',
            limit = '500',
        })
    -- Split on whether the row has a chance, not on whether it is a drop.
    -- `{{ItemDropRow}}` draws `1 in INF` for a row without one, which reads as a
    -- rate. A chanceless drop goes in the other table, where the Type column
    -- says Drop and no rate is claimed.
    local name = one.Name or mw.title.getCurrentTitle().subpageText
    local hand = written(name)
    local seen = {}

    local dropped, rest = {}, {}
    for _, row in ipairs(rows) do
        -- A written source replaces the read one describing the same thing: it
        -- links the section that explains it and names the exact node.
        local mine = nil
        for _, said in ipairs(hand) do
            if same_source(row.SourceName or '',
                           (said.Source or '') .. ' ' .. (said.SpecialText or '')) then
                mine = said
                break
            end
        end
        if mine ~= nil then
            -- The label only. The written link and blurb replace the read name;
            -- the chance and quantity stay, and the row stays in the table that
            -- has a Chance column.
            row = {
                Kind = row.Kind, Chance = row.Chance, Quantity = row.Quantity,
                SourceName = written_cell(mine), Page = '', Written = true,
            }
            seen[mine] = true
        end
        if row.Kind == 'Drop' and (row.Chance or '') ~= '' then
            dropped[#dropped + 1] = row
        else
            rest[#rest + 1] = row
        end
    end
    if #dropped == 0 and #rest == 0 and #hand == 0 then
        -- Not `Unobtainable`. Nothing the bot reads gives this item out and no
        -- editor has written a source down either, which is a narrower claim
        -- than the wiki's.
        return "''No source recorded.''"
    end
    local parts = {}
    local spare = {}
    for _, said in ipairs(hand) do
        if not seen[said] then spare[#spare + 1] = said end
    end
    for _, part in ipairs({ drops(dropped, name), others(rest, name, spare) }) do
        if part ~= '' then parts[#parts + 1] = part end
    end
    -- Wrapped so the infobox's Source row has somewhere to send a reader when
    -- there are more sources than a line can hold.
    return frame:preprocess('<div id="' .. ANCHOR .. '">\n' ..
                            table.concat(parts, '\n') .. '\n</div>')
end

return p
