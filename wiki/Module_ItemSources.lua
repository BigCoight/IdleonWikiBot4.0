local p = {}

local Lookup = require('Module:ItemLookup')
local T = require('Module:GameTable')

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
    EventBox = 'Event box',
    EventMinigame = 'Event minigame',
    LimitedSpecial = 'Limited Special',
    ItemUse = 'Item use',
    RandomEvent = 'Random event',
    CardPack = 'Card Pack',
    LiquidShop = 'Liquid Shop',
    Bubble = 'Bubble',
    Arcade = 'Minigame Reward',
    Crossover = 'Event',
    Mining = 'Mining',
    Choppin = 'Choppin',
    Catching = 'Catching',
    Trapping = 'Trapping',
    Forge = 'Forge',
    ObolCombining = 'Obol Combining',
    Dungeon = 'Dungeon',
    Worship = 'Worship',
    Talent = 'Talent',
    StarSign = 'Star Sign',
    IslandExpedition = 'Island Expedition',
    EventDrop = 'Event drop',
    Code = 'Game code',
    Custom = 'Other',
}

-- Where a kind's own page is, for a source the game never names: a recipe's
-- source is the anvil and nothing else, so `Smithing` is the whole answer.
-- Only the kinds that have a page are here; `Flurbo Shop` and `Skull Shop` have
-- none, so they are drawn as words.
local KIND_PAGE = {
    Recipe = 'Smithing',
    AnvilProduce = 'Anvil',
    Refinery = 'Refinery',
    PostOffice = 'Post Office',
    GemShop = 'Gem Shop',
    Bundle = 'Bundle',
    Keychain = 'Keychains',
    EventMinigame = 'Events',
    LimitedSpecial = 'Gem Shop/Limited Specials',
    Arcade = 'Arcade',
    Crossover = 'Events/Idle Skilling Crossover',
    Forge = 'Forging',
    RandomEvent = 'Random Events',
    Dungeon = 'Dungeons',
    EventDrop = 'Events',
    Trapping = 'Trapping',
    LiquidShop = 'Alchemy#Liquid_Shop',
}

-- The page each kind's Type cell links: the page about that way of getting
-- an item. A kind with no such page is drawn as words. A bubble links its
-- own cauldron's page, which its row carries (see `kind_cell`).
local TYPE_PAGE = {
    Recipe = 'Smithing',
    AnvilProduce = 'Smithing#Anvil_Production',
    GemShop = 'Gem Shop',
    FlurboShop = 'Dungeons#Flurbo_Shop',
    SkullShop = "Killroy's Slaughterhouse#Skull_Shop",
    WeeklyShop = 'Weekly Battles',
    Bundle = 'Gem Shop',
    Refinery = 'Construction#Refinery',
    Quest = 'Quests',
    PostOffice = 'Post Office',
    TaskUnlock = 'Tasks',
    Keychain = 'Keychains',
    EventBox = 'Events',
    EventMinigame = 'Events',
    LimitedSpecial = 'Gem Shop/Limited Specials',
    RandomEvent = 'Random Events',
    CardPack = 'Card Packs',
    LiquidShop = 'Alchemy#Liquid_Shop',
    Arcade = 'Arcade',
    Crossover = 'Events/Idle Skilling Crossover',
    Mining = 'Mining',
    Choppin = 'Choppin',
    Catching = 'Catching',
    Trapping = 'Trapping',
    Forge = 'Forging',
    ObolCombining = 'Obols#Obol_Combining',
    Dungeon = 'Dungeons',
    Worship = 'Worship',
    Talent = 'Talents',
    StarSign = 'Star Signs',
    IslandExpedition = 'Island Expeditions',
    EventDrop = 'Events',
}

-- The kinds named by a Gem Shop offer: the shop's link, then the offer's own
-- title where the bot kept one (it drops a title that only repeats the item).
local SHOP_TITLED = { GemShop = true, LimitedSpecial = true }

-- Kinds whose `SourceName` is reliably a page title, so the name may be linked
-- without being told which page it is.
--
-- A quest is not a page and its NPC is, which is why `Quest` links the
-- reference instead. A shop, the Post Office, a bundle and the refinery name
-- no page, so their names are drawn as words.
-- An event box and an item used are items, and a random event's boss is a
-- monster: each has a page under its name.
local LINKED = { Drop = true, TaskUnlock = true, EventBox = true, ItemUse = true,
    RandomEvent = true, CardPack = true, ObolCombining = true }

-- Kinds whose `SourceName` only says which part of the kind's page: an Arcade
-- prize's bucket. The kind's page stays the link: `[[Arcade]] (Dementia)`.
local QUALIFIED = { Arcade = true }

-- The category an article joins when an editor removes a source the bot read,
-- so every removal can be found and dropped once the bot is fixed.
local REMOVED_CATEGORY = 'Pages removing a game source'

-- A page whose `Update=yes` call matches no source the bot reads.
local UNMATCHED_CATEGORY = 'Pages updating a source the game does not give'

-- The Cargo table `Template:ItemWrittenSourceStore` fills.
local WRITTEN = 'WrittenSourceData'

-- The kinds that are here for a while and then not, for a list's event flag.
local TIMELY = { EventBox = true, EventMinigame = true, LimitedSpecial = true }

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
--- Which shared table the monster rolled to reach this item, and how often.
--
-- Tells apart the rows of a monster that reaches one item through several
-- tables. The roll count is drawn only where it is not 1.
--
-- The rate already accounts for it -- `1 - (1 - chance)^rolls` -- so this
-- explains the number rather than correcting it.
local function route(one)
    -- What the source waits on, as ItemSourceData holds it ready to show.
    local waits = (one.WaitsOn or '') ~= '' and (' ' .. one.WaitsOn) or ''
    -- A monster reaching the item through several shared tables (see `joined`):
    -- the tables named, each one's own odds in the hover.
    if one.Tables then
        local named = mw.text.listToText(one.Tables, ', ', ' and ')
        return waits .. ' <small title="' .. mw.text.encode(one.TablesTip) .. '" style="cursor:help">' ..
            "''(via " .. named .. ")''</small>"
    end
    local table_name = one.SharedTable or ''
    if table_name == '' then return waits end
    local rolls = tonumber(one.Rolls)
    local said = 'via ' .. table_name
    if rolls ~= nil and rolls ~= 1 then
        said = said .. ', ' .. T.figure(rolls) .. ' rolls'
    end
    return waits .. " <small>''(" .. said .. ")''</small>"
end

--- When a time-limited source ran, and whether it still gives the item.
--
-- `RanIn` is the event editions, or the Limited Specials periods by the day each
-- started; `Gone` is set where the current build no longer gives the item that
-- way.
local function timely(one)
    local when = one.RanIn or ''
    local gone = (one.Gone or '') == '1'
    if when == '' and not gone then return '' end
    local said = when
    if gone then
        said = said ~= '' and (said .. '; no longer available') or 'no longer available'
    end
    return " <small>''(" .. said .. ")''</small>"
end

local function cell(one)
    local name = one.SourceName or ''
    -- A row an editor wrote carries its own link already.
    if one.Written then return name end
    if SHOP_TITLED[one.Kind] then
        local shop = '[[' .. KIND_PAGE[one.Kind] .. '|Gem Shop]]'
        return name ~= '' and (shop .. ' &ndash; ' .. name) or shop
    end
    local page = one.Page or ''
    if page ~= '' then
        return '[[' .. page .. '|' .. (name ~= '' and name or page) .. ']]'
    end
    if one.Kind == 'Quest' and (one.Reference or '') ~= '' then
        local npc = '[[' .. one.Reference .. ']]'
        return name ~= '' and (npc .. ' &mdash; ' .. name) or npc
    end
    -- A recipe's reference is its place on the anvil, `<tab>:<position>`.
    if one.Kind == 'Recipe' then
        local tab, at = (one.Reference or ''):match('^(%d+):(%d+)$')
        if tab then
            return '[[' .. KIND_PAGE.Recipe .. ']] (Tab ' .. tab .. ', Recipe ' .. at .. ')'
        end
    end
    if LINKED[one.Kind] and name ~= '' then
        return '[[' .. name .. ']]'
    end
    if QUALIFIED[one.Kind] and name ~= '' and KIND_PAGE[one.Kind] then
        return '[[' .. KIND_PAGE[one.Kind] .. ']] (' .. name .. ')'
    end
    -- No name of its own. `NamedBy` says `Kind` where the kind is the whole
    -- answer -- a recipe's source is the anvil -- so the kind is drawn, linked
    -- where it has a page. `Unnamed` is where nothing in the game spells one
    -- out, and a dash is the honest answer to that.
    if name ~= '' then return name end
    local page = KIND_PAGE[one.Kind]
    if page ~= nil then return '[[' .. page .. ']]' end
    local said = KIND[one.Kind]
    return said ~= nil and said or '&mdash;'
end

--- The Type cell: the kind's label, linked to the page about it where one is
-- known. A bubble's page is its cauldron's, the row's own page less its
-- heading.
local function kind_cell(one)
    local label = KIND[one.Kind] or one.Kind or ''
    local page = TYPE_PAGE[one.Kind]
    if one.Kind == 'Bubble' and (one.TypePage or '') ~= '' then
        page = one.TypePage
    end
    if page == nil or label == '' then return label end
    return '[[' .. page .. '|' .. label .. ']]'
end

local function number(text)
    if text == nil or text == '' then return '' end
    return text
end

--- The chance to draw, or '' where there is none to draw.
--
-- Zero is not a rate. It marks a drop whose odds the game's tables do not
-- carry, and `{{Chancedisplay|0}}` draws that as `1 in INF`.
local function measured(text)
    if text == nil or text == '' then return '' end
    local value = tonumber(text)
    if value == nil or value == 0 then return '' end
    return text
end

--- One row for a monster that reaches the item through several shared tables.
--
-- A monster's drop list can roll more than one shared table on every kill
-- (Amarok rolls DropTable1, 2 and 3), so the item comes from it several ways.
-- The reader's question is how likely it is per kill: the joined row's chance
-- is that of getting it from at least one table, 1 minus every table missing;
-- its amount is each table's amount in turn; the tables are named, and each
-- one's own odds are in the hover. Rows keep the order of the first.
local function joined(dropped)
    local out, at = {}, {}
    for _, one in ipairs(dropped) do
        local key = (one.Kind == 'Drop' and (one.SharedTable or '') ~= '')
            and ((one.Reference or '') .. '|' .. (one.SourceName or '') .. '|' .. (one.WaitsOn or ''))
            or nil
        if key and at[key] then
            table.insert(at[key].parts, one)
        else
            local row = one
            if key then
                row = setmetatable({ parts = { one } }, { __index = one })
                at[key] = row
            end
            out[#out + 1] = row
        end
    end
    for _, row in ipairs(out) do
        if row.parts and #row.parts > 1 then
            local miss, amounts, seen, names, tips = 1, {}, {}, {}, {}
            for _, one in ipairs(row.parts) do
                local chance = tonumber(one.Chance) or 0
                miss = miss * (1 - chance)
                local amount = one.Quantity or ''
                if amount ~= '' and not seen[amount] then
                    seen[amount] = true
                    amounts[#amounts + 1] = amount
                end
                names[#names + 1] = one.SharedTable
                local rolls = tonumber(one.Rolls)
                tips[#tips + 1] = one.SharedTable ..
                    ((rolls and rolls ~= 1) and (', ' .. T.figure(rolls) .. ' rolls') or '') ..
                    ': ' .. string.format('%.4g', chance * 100) .. '%' ..
                    (amount ~= '' and (', ' .. amount .. ' each') or '')
            end
            row.Chance = T.figure(1 - miss)
            row.Quantity = table.concat(amounts, ' / ')
            row.Tables = names
            row.TablesTip = table.concat(tips, '; ')
        end
    end
    return out
end

--- A drop the game gives odds of zero, which is no source to draw.
--
-- The row says the item falls from something at a rate that cannot happen. It
-- is not the same as a drop carrying no rate at all -- a fishing pool has no
-- chance field and is a source -- so the test is that a rate is stated and is
-- zero.
local function impossible(row)
    return row.Kind == 'Drop' and (row.Chance or '') ~= ''
        and tonumber(row.Chance) == 0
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
    -- One label saying everything the other does. Two words in common is not
    -- enough: `Eternal Card Pack` and `Galaxy Card Pack` share two and are two
    -- packs, and one word in common is `Gold Ore` against `Gold Chest`.
    return only_left == 0 or only_right == 0
end

--- What an editor has written down about where this item comes from.
--
-- Drawn as rows of their own, after the game's; a note never replaces a
-- source the bot reads. `Remove=yes` takes a read source out instead, and
-- `Update=yes` takes it out and draws the call in its place, keeping the read
-- source's chance, quantity and type where the call leaves them out.
--
-- Sources the game's tables do not hold: Copper Ore's chest is read from the
-- game, and the vein it is mined from is written here.
--
-- `WrittenSourceData`, which the item pages fill themselves, a call per source.
local function written(name)
    local rows = mw.ext.cargo.query(WRITTEN,
        'Source,Link,SpecialText,Category,Chance,Quantity,Remove,Updating',
        { where = 'Item LIKE "' .. likeness(name) .. '"', limit = '200' })
    local out, removed = {}, {}
    for _, row in ipairs(rows) do
        -- An unsubstituted parameter belongs to no item.
        if (row.Source or '') ~= ''
                and not mw.ustring.find(row.Source, '{{{', 1, true) then
            if (row.Remove or '0') == '1' then
                removed[#removed + 1] = row
            else
                -- An update removes the source it matches and is drawn itself.
                if (row.Updating or '0') == '1' then removed[#removed + 1] = row end
                out[#out + 1] = row
            end
        end
    end
    return out, removed
end

--- Whether an editor removed this read source: a `Remove=yes` row whose
-- words match it, as an overwrite's do. An `Update=yes` row matches on its
-- `Source` alone: its `SpecialText` is what it adds, not what it names.
local function removed_by(row, removed, removals_only)
    -- A source named only by its kind (a Gem Shop grant) is matched by the
    -- label it is drawn with.
    local name = row.SourceName or ''
    if name == '' then name = KIND[row.Kind] or row.Kind or '' end
    for _, said in ipairs(removed) do
        local update = (said.Updating or '0') == '1'
        local label = said.Source or ''
        if not update then label = label .. ' ' .. (said.SpecialText or '') end
        if not (removals_only and update) and same_source(name, label) then
            return true
        end
    end
    return false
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

--- Each `Update=yes` row takes what it leaves out from the read source it
-- updates: its chance, its quantity and its type. Returns how many update no
-- read source.
local function inherit(hand, rows)
    local unmatched = 0
    for _, said in ipairs(hand) do
        if (said.Updating or '0') == '1' then
            local found
            for _, row in ipairs(rows) do
                if removed_by(row, { said }) then found = row break end
            end
            if found == nil then
                unmatched = unmatched + 1
            else
                if (said.Chance or '') == '' or tonumber(said.Chance) == 0 then said.Chance = found.Chance end
                if (said.Quantity or '') == '' then said.Quantity = found.Quantity end
                if (said.Category or '') == '' or said.Category == 'None' then
                    said.Category = KIND[found.Kind] or found.Kind
                end
            end
        end
    end
    return unmatched
end

local function written_kind(row)
    local category = row.Category or ''
    if category ~= '' and category ~= 'None' then return category end
    return 'Noted by an editor'
end

--- Every way the item is obtained, in one table.
--
-- One table rather than two. The split was `{{detdrops}}`'s: it has a Chance
-- column and nothing else, so a quest reward and a shop purchase had to go
-- somewhere separate. This draws the Type column itself, and a source that is
-- given rather than rolled for shows a dash where a rate would be.
--
-- Drops lead, because a rate is what most readers come for, and the sources an
-- editor wrote that match nothing the bot found close the table.
local function sources(dropped, rest, hand, name)
    if #dropped == 0 and #rest == 0 and #hand == 0 then return '' end
    -- The head `{{ItemDropHead}}` draws, without its caption and fold: the
    -- section box around the table is both.
    local out = { '{| class="wikitable sortable"\n! Source\n! Type\n! Chance\n! Quantity' }
    -- Each cell is passed by name: a cell holding a tag with an `=` in it (the
    -- hover of a joined row) would otherwise be read as a named argument.
    local function row(source, kind, chance, amount)
        return '{{ItemDropRow|1=' .. source .. '|2=' .. kind .. '|3=' .. chance .. '|4=' .. amount .. '}}'
    end
    for _, one in ipairs(dropped) do
        out[#out + 1] = row(cell(one) .. route(one) .. timely(one), kind_cell(one),
            measured(one.Chance), number(one.Quantity))
    end
    for _, one in ipairs(rest) do
        out[#out + 1] = row(cell(one) .. route(one) .. timely(one), kind_cell(one), '', number(one.Quantity))
    end
    for _, said in ipairs(hand) do
        -- A written row states its own rate where somebody has measured one.
        -- Left out it draws a dash, which says less than a guess.
        out[#out + 1] = row(written_cell(said), written_kind(said), measured(said.Chance), number(said.Quantity))
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

--- Each source once, as the infobox and the tooltip name them: in the order the
-- item lists them, drops first, then the sources an editor wrote down.
--
-- Built from the same rows as the tables below the box, so the two cannot
-- disagree. A name nothing can link is still drawn: the rates are in the table
-- underneath.
local function named(internal, name)
    local rows = mw.ext.cargo.query('ItemSourceData',
        'Kind,Reference,SourceName,Page,Chance',
        { where = 'Item="' .. internal .. '"', orderBy = 'Ordering', limit = '500' })
    local hand, removed = written(name or '')
    local out, seen = {}, {}
    local function put(text)
        if text ~= '' and text ~= '&mdash;' and not seen[text] then
            seen[text] = true
            out[#out + 1] = text
        end
    end
    for _, row in ipairs(rows) do
        -- The game's sources as it gives them; the notes follow, each its own.
        if removed_by(row, removed) or impossible(row) then -- nothing to name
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
        put(written_cell(said))
    end
    return out
end

--- The same sources, joined into the one line an infobox has room for.
--
-- @param internal the item's internal name
-- @param name the item's display name, for the written rows
-- @return wikitext, or '' where nothing gives the item out
function p.summary(internal, name)
    local out = named(internal, name)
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

--- The same sources as words, for an item's tooltip: the first `most` named,
-- the rest counted.
--
-- A tooltip is an attribute, where a link cannot be drawn, so each name is the
-- words its link shows. Not capped to hide a single source.
--
-- @param internal the item's internal name
-- @param name the item's display name, for the written rows
-- @param most how many sources are named before the rest are counted
-- @return the line, or '' where nothing gives the item out
function p.brief(internal, name, most)
    local out = {}
    for _, said in ipairs(named(internal, name)) do
        said = mw.ustring.gsub(said, '%[%[[^%]|]*|([^%]]*)%]%]', '%1')
        said = mw.ustring.gsub(said, '%[%[([^%]]*)%]%]', '%1')
        out[#out + 1] = said
    end
    if #out <= most + 1 then return table.concat(out, ', ') end
    return table.concat(out, ', ', 1, most) .. ' and ' .. (#out - most) .. ' other sources'
end

--- The Source line for many items at once, for a list table.
--
-- Two queries for the whole list rather than two per item: a list of 280 cards
-- asking one at a time is 560 Cargo queries and the page runs out of Lua time
-- before it finishes.
--
-- @param wanted list of { internal = ..., name = ... }
-- @return a map from internal name to wikitext, one to whether anything gives
--         the item out at all, one to whether any of it is an event, one to
--         whether any of it is a dungeon, and one holding the rate and
--         quantity a list can show
function p.bulk(wanted)
    local internals, names = {}, {}
    for _, one in ipairs(wanted) do
        internals[#internals + 1] = '"' .. one.internal .. '"'
        names[#names + 1] = '"' .. likeness(one.name) .. '"'
    end
    if #internals == 0 then return {}, {} end

    local read, hand = {}, {}
    for _, row in ipairs(mw.ext.cargo.query('ItemSourceData',
        'Item,Kind,Reference,SourceName,Page,Chance,Quantity,RanIn,Gone',
        { where = 'Item IN (' .. table.concat(internals, ',') .. ')',
          orderBy = 'Item,Ordering', limit = '5000' })) do
        read[row.Item] = read[row.Item] or {}
        table.insert(read[row.Item], row)
    end
    local cut = {}
    for _, row in ipairs(mw.ext.cargo.query(WRITTEN,
        'Item,Source,Link,SpecialText,Category,EventRules,Chance,Quantity,Remove,Updating',
        { where = 'Item IN (' .. table.concat(names, ',') .. ')', limit = '5000' })) do
        if (row.Source or '') ~= '' and not mw.ustring.find(row.Source, '{{{', 1, true) then
            -- An update is both: it removes the read source and is drawn.
            local update = (row.Updating or '0') == '1'
            for _, into in ipairs((row.Remove or '0') == '1' and { cut } or update and { cut, hand } or { hand }) do
                into[row.Item] = into[row.Item] or {}
                table.insert(into[row.Item], row)
            end
        end
    end

    local said, known, seasonal, dungeon, rate = {}, {}, {}, {}, {}
    for _, one in ipairs(wanted) do
        local theirs, removed = hand[one.name] or {}, cut[one.name] or {}
        inherit(theirs, read[one.internal] or {})
        local mine = {}
        for _, row in ipairs(read[one.internal] or {}) do
            if not removed_by(row, removed) then mine[#mine + 1] = row end
        end
        -- An event source says so three ways, and any of them counts: the
        -- category an editor picked, the page it links, and the flag for a
        -- drop that only happens while an event runs.
        -- An item is limited when every source it has is: one that also has
        -- a source with no end belongs with the rest.
        local timely, lasting = 0, 0
        for _, row in ipairs(mine) do
            if impossible(row) then
                -- not a source a reader can be shown
            elseif TIMELY[row.Kind] then
                timely = timely + 1
            else
                lasting = lasting + 1
            end
        end
        for _, row in ipairs(theirs) do
            -- Limited: here for a while and then not. An event is one way of
            -- being limited and the shops are another -- the Gem Shop's
            -- Limited Specials, and what it has retired -- so the test is
            -- wider than the word `Event`.
            --
            -- `Events` and `Events/Easter` both name an event. The link is the
            -- inside of one, so what follows the page is `/`, `|` or `#`, or
            -- nothing at all.
            local link = row.Link or ''
            local category = row.Category or ''
            if category == 'Event' or category == 'Limited'
                    or category == 'Retired'
                    or (row.EventRules or '0') == '1'
                    or link == 'Events'
                    or mw.ustring.find(link, '^Events[/|#]')
                    or mw.ustring.find(link, '#Limited')
                    or mw.ustring.find(link, '#Retired') then
                timely = timely + 1
            else
                lasting = lasting + 1
            end
            if mw.ustring.find(mw.ustring.lower((row.Category or '') .. ' ' ..
                                                (row.Link or '')), 'dungeon') then
                dungeon[one.internal] = true
            end
        end
        if timely > 0 and lasting == 0 then seasonal[one.internal] = true end
        local out, seen = {}, {}
        local shown = 0
        for _, row in ipairs(mine) do
            if not impossible(row) then
                shown = shown + 1
                local text = cell(row)
                -- A source with no name of its own is named by its kind: a
                -- recipe's source is the anvil, and `cell` draws a dash rather
                -- than repeat the item's own name. The item page has a Type
                -- column to say so and a list has only this one, so the kind
                -- goes in it.
                if text == '' or text == '&mdash;' then
                    text = KIND[row.Kind] or row.Kind or ''
                end
                if text ~= '' and not seen[text] then
                    seen[text] = true
                    out[#out + 1] = text
                end
            end
        end
        for _, row in ipairs(theirs) do
            local text = written_cell(row)
            if not seen[text] then
                seen[text] = true
                out[#out + 1] = text
            end
        end
        -- What a list can put in a Chance or Quantity column. An item with
        -- several sources has several of each, so the answer is the span they
        -- cover: one value where they agree, and the two ends where they do
        -- not. Picking one of them would say a rate the item does not have.
        local chances, amounts = {}, {}
        local function gather(rows)
            for _, row in ipairs(rows) do
                -- A zero is the game holding no rate, not a rate of zero, and
                -- one in the span would drag the low end to `1 in INF`.
                local c = tonumber(measured(row.Chance))
                if c ~= nil then chances[#chances + 1] = c end
                local q = tonumber(row.Quantity)
                if q ~= nil then amounts[#amounts + 1] = q end
            end
        end
        gather(mine)
        gather(theirs)
        local function span(values, draw)
            if #values == 0 then return '' end
            local low, high = values[1], values[1]
            for _, v in ipairs(values) do
                if v < low then low = v end
                if v > high then high = v end
            end
            if low == high then return draw(low) end
            return draw(low) .. ' &ndash; ' .. draw(high)
        end
        rate[one.internal] = {
            chance = span(chances, function(v)
                return '{{Chancedisplay|' .. T.figure(v) .. '}}'
            end),
            quantity = span(amounts, function(v)
                return T.figure(v)
            end),
        }
        -- Obtainable means a source a reader can be shown. A row the game
        -- gives odds of zero is not one, so an item holding only those is as
        -- unobtainable as an item holding none.
        known[one.internal] = shown > 0 or #theirs > 0
        if #out > SUMMARY_MOST then
            local kept = {}
            for at = 1, SUMMARY_MOST do kept[at] = out[at] end
            kept[#kept + 1] = "''and more''"
            out = kept
        end
        said[one.internal] = table.concat(out, ', ')
    end
    return said, known, seasonal, dungeon, rate
end

--- The Source cell for a row of a list, as `{{#invoke:ItemSources|line|...}}`.
--
-- `p.summary` takes its two arguments directly, which is how `Module:ItemBox`
-- calls it. An `#invoke` hands over a frame instead, so a list needs this to
-- reach the same answer.
--
-- @param 1 the item's internal name
-- @param 2 the item's name, for the sources an editor wrote
function p.line(frame)
    return p.summary(frame.args[1] or '', frame.args[2] or '')
end

function p.render(frame)
    local given = frame.args[1] or frame.args.item or ''
    local one, problem = Lookup.one(given)
    if problem then return problem end
    local rows = mw.ext.cargo.query(
        'ItemSourceData',
        'Kind,Reference,SourceName,Page,Quantity,Chance,NamedBy,SharedTable,Rolls,WaitsOn,RanIn,Gone',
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
    local hand, removed = written(name)
    local unmatched = inherit(hand, rows)
    local cut = 0

    local dropped, rest = {}, {}
    for _, row in ipairs(rows) do
        -- A bubble's Type links its cauldron: the row's page less its heading.
        if row.Kind == 'Bubble' and (row.Page or '') ~= '' then
            row.TypePage = mw.ustring.match(row.Page, '^[^#]+')
        end
        -- A source an editor removed is not drawn at all.
        if removed_by(row, removed) then
            -- Only a removal files the page as removing a source.
            if removed_by(row, removed, true) then cut = cut + 1 end
            row = nil
        end
        -- A read row is drawn as the game gives it. An editor's note never
        -- replaces it: each note is a row of its own, after the game's.
        if row == nil or impossible(row) then -- nothing to draw
        elseif measured(row.Chance) ~= '' then
            dropped[#dropped + 1] = row
        else
            rest[#rest + 1] = row
        end
    end
    -- Categories are added to articles only.
    local article = mw.title.getCurrentTitle().namespace == 0
    local category = (cut > 0 and article) and ('[[Category:' .. REMOVED_CATEGORY .. ']]') or ''
    if unmatched > 0 and article then category = category .. '[[Category:' .. UNMATCHED_CATEGORY .. ']]' end
    if #dropped == 0 and #rest == 0 and #hand == 0 then
        -- Not `Unobtainable`. Nothing the bot reads gives this item out and no
        -- editor has written a source down either, which is a narrower claim
        -- than the wiki's.
        return "''No source recorded.''" .. category
    end
    -- `{{ItemDropHead}}` filed every page drawing one under Droptables.
    if mw.title.getCurrentTitle().namespace == 0 then category = category .. '[[Category:Droptables]]' end
    -- A section box as wide as its table, folding like every GameTable's. Its
    -- id is where the infobox's Source row sends a reader when there are more
    -- sources than a line can hold.
    return frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        frame:preprocess(T.sectionStart({ id = ANCHOR, name = 'Sources for ' .. name, class = 'gt-section-fit' }) ..
            sources(joined(dropped), rest, hand, name) .. T.sectionEnd()) .. category
end

return p