local p = {}

-- The label a reader sees for each `Kind`, taken from what the game does rather
-- than invented here: `SourceKind` in the bot documents every one of these in a
-- line, and these are those lines shortened to fit a cell.
local KIND = {
    Drop = 'Drop',
    Recipe = 'Crafted at the anvil',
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

-- An apostrophe cannot reach a Cargo query: Cargo strips backslashes before
-- building SQL, so it ends the string and the query fails rather than missing.
-- `NameKey` is the name with them removed, and matching on it is why it exists.
local function nameKey(text)
    return (text:gsub("'", ''))
end

-- The one `ItemData` row this page is about, by the same rule the infobox uses:
-- the argument when given, and otherwise the page's own title.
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

-- What goes in a Source cell: a link where we know a page, and plain words
-- where we do not.
--
-- **A name is not a page title and this does not pretend otherwise.** `Page` is
-- hand-written in the bot's overrides and is the only column that promises to
-- be one, so it wins wherever it is filled. A quest links the NPC that gives it
-- because that is the page a reader wants and the quest itself has none.
local function cell(one)
    local name = one.SourceName or ''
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
local function others(rows, name)
    if #rows == 0 then return '' end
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
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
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
    local dropped, rest = {}, {}
    for _, row in ipairs(rows) do
        if row.Kind == 'Drop' and (row.Chance or '') ~= '' then
            dropped[#dropped + 1] = row
        else
            rest[#rest + 1] = row
        end
    end
    if #dropped == 0 and #rest == 0 then
        -- Not `Unobtainable`. The bot reads the game's own tables and this item
        -- is in none of them, which is a different claim from the wiki's: a
        -- source written down by hand lives in `ExtraSourceData` and nothing
        -- here has read it.
        return "''No source recorded in the game's own tables.''"
    end
    local name = one.Name or mw.title.getCurrentTitle().text
    local parts = {}
    for _, part in ipairs({ drops(dropped, name), others(rest, name) }) do
        if part ~= '' then parts[#parts + 1] = part end
    end
    return frame:preprocess(table.concat(parts, '\n'))
end

return p
