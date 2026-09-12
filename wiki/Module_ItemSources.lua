local p = {}

local Lookup = require('Module:ItemLookup')

-- The label a reader sees for each `Kind`, taken from what the game does rather
-- than invented here: `SourceKind` in the bot documents every one of these in a
-- line, and these are those lines shortened to fit a cell.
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
-- **Measured, not assumed.** Of the non-drop rows, `TaskUnlock` names a page on
-- 48 of 48 and `Quest` names one on 5 of 595 -- a quest is not a page, its NPC
-- is, which is why `Quest` links the reference instead. Every other kind is
-- under a fifth: `Vendor` names a town on 26 of 149, and `GemShop`,
-- `PostOffice`, `Bundle` and `Refinery` name a page on none at all. Linking
-- those would put red links on pages that have never had one.
local LINKED = { Drop = true, TaskUnlock = true }

-- How many sources the infobox's one-line Source row names before it stops.
-- See `p.summary`.
local SUMMARY_MOST = 6

-- Where the infobox's Source row sends a reader for the rest. The tables below
-- are wrapped in it.
local ANCHOR = 'ItemSources'

-- What goes in a Source cell: a link where we know a page, and plain words
-- where we do not.
--
-- **A name is not a page title and this does not pretend otherwise.** `Page` is
-- hand-written in the bot's overrides and is the only column that promises to
-- be one, so it wins wherever it is filled. A quest links the NPC that gives it
-- because that is the page a reader wants and the quest itself has none.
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
    -- Empty on purpose. `NamedBy` says `Kind` where the kind is the whole
    -- answer -- a recipe's source is the anvil and repeating the item's own
    -- name back at a reader standing on its page identifies nothing -- and
    -- `Unnamed` where nothing in the game spells one out. Neither earns a
    -- guess, and the Type column beside this one already says what it is.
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

-- The words of a label, lowercased, the short ones dropped. Two labels have to
-- meet somewhere other than on the exact string: theirs is free text an editor
-- typed and ours is built from the game, so `Mining-Copper Vein` has to be
-- recognised as `Mining Copper`.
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
-- **`ExtraSourceData` is mostly sources the game's own tables do not hold.**
-- Measured across the wiki: of 1,224 usable rows, 140 name a source we already
-- publish and the rest do not -- 816 for items that have some other source here,
-- 236 for items that have none at all. Copper Ore is the plain case: the bot
-- sees the chest that drops it, and an editor wrote down the vein it is mined
-- from.
local function written(name)
    local rows = mw.ext.cargo.query('ExtraSourceData',
        'Source,Link,SpecialText,Category',
        { where = 'Item LIKE "' .. likeness(name) .. '"', limit = '200' })
    local out = {}
    for _, row in ipairs(rows) do
        -- `{{{Item}}}` is an unsubstituted parameter from a call somebody got
        -- wrong; six rows of the table are that and belong to no item.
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
-- **`{{detdrops}}` draws it, not this.** The template takes source, chance and
-- quantity positionally and every hand-written drop table on the wiki calls it
-- that way, so a table built here renders identically to one an editor typed --
-- by construction, rather than by a stylesheet kept in step.
local function drops(rows, name)
    if #rows == 0 then return '' end
    local out = { '{{detdrops/head|Detailed Drop Details for ' .. name .. '}}' }
    for _, one in ipairs(rows) do
        out[#out + 1] = '{{detdrops|' .. cell(one) .. '|' ..
            number(one.Chance) .. '|' .. number(one.Quantity) .. '}}'
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

-- Everything that is not a drop, which is everything with no chance attached:
-- a quest reward is given, not rolled for, and a shop sells what it sells.
-- `{{detdrops}}` has a Chance column and cannot hold these.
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
-- **The box's Source row, built from this table rather than from the wiki's
-- `ItemSources` blob.** That blob is a second copy of the answer, kept by hand;
-- this is the one the tables below the box already draw, so the two cannot
-- disagree.
--
-- Each source once, in the order the item lists them, drops first. A name
-- nothing can link is still worth saying: the row is a summary, and a reader
-- who wants the rates has the table underneath.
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
    -- **Capped, because the row is a line and some items have 224 of these.**
    -- Silver Pen and Lucky Lad drop from every monster in the game. The median
    -- item has one source and the mean is three, so a cap at six leaves 92% of
    -- them whole.
    --
    -- **The overflow is a link to the table, not a count.** `and 34 more` tells
    -- a reader nothing they can act on; the tables this module draws are on the
    -- same page and hold every source with its rate, so the row points at them.
    -- Only capped when the tail hides more than it costs: standing in for a
    -- single source is not worth a line of its own.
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
    -- `{{detdrops}}`'s middle column is the chance and it draws `1 in INF` for
    -- a row without one, which is a rate nobody has ever measured rather than
    -- a missing value. 14 drop rows have no chance: they go in the other table,
    -- where the Type column says Drop and nothing has to be invented.
    local name = one.Name or mw.title.getCurrentTitle().subpageText
    local hand = written(name)
    local seen = {}

    local dropped, rest = {}, {}
    for _, row in ipairs(rows) do
        -- A source an editor has written down replaces ours describing the same
        -- thing: theirs links the section that explains it and names the exact
        -- node, which is more than a name.
        local mine = nil
        for _, said in ipairs(hand) do
            if same_source(row.SourceName or '',
                           (said.Source or '') .. ' ' .. (said.SpecialText or '')) then
                mine = said
                break
            end
        end
        if mine ~= nil then
            -- **The written row replaces the label, not the row.** Dropping
            -- ours and appending theirs moved a drop into the table that has no
            -- Chance column, so a 100% drop lost its rate on the way. Their
            -- link and blurb are better than our name; our chance and quantity
            -- are better than nothing.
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
