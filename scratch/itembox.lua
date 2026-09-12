local p = {}

-- ItemData column -> the {{InfoItem}} parameter it fills. Only what the box
-- draws: the table carries more, and a parameter the box has no use for would
-- be noise in the call.
local ARGUMENT = {
    Type = 'type', ItemClass = 'class', LevelReqToEquip = 'level',
    Level = 'level', Rarity = 'rarity',
    WeaponPower = 'weaponpower', SkillPower = 'skillpower', Speed = 'speed',
    Strength = 'str', Agility = 'agi', Wisdom = 'wis', Luck = 'luck',
    Misc1 = 'misc', Misc2 = 'misc2', MaxCharge = 'charge', Reach = 'reach',
    UpgradeSlotsLeft = 'upgrade', Defence = 'defence', Skill = 'skill',
    Description = 'description', SellPrice = 'sellprice', Tier = 'tier',
    Family = 'family',
}

-- `LevelReqToEquip` first and `Level` after it, both filling `level`: a bag
-- or a chest has no equip requirement and carries its level in the other
-- column, and the first one present wins.
local ORDER = {
    'Type', 'ItemClass', 'LevelReqToEquip', 'Level', 'Rarity',
    'WeaponPower', 'SkillPower',
    'Speed', 'Strength', 'Agility', 'Wisdom', 'Luck', 'Misc1', 'Misc2',
    'MaxCharge', 'Reach', 'UpgradeSlotsLeft', 'Defence', 'Skill',
    'Description', 'Tier', 'Family',
}

-- An apostrophe cannot reach a Cargo query: Cargo strips backslashes before
-- building SQL, so it ends the string and the query fails rather than missing.
-- `NameKey` is the name with them removed, and matching on it is why it exists.
local function nameKey(text)
    return (text:gsub("'", ''))
end

-- What the wiki calls an item's sell price, for anything craftable: the raw
-- materials it comes to, each at its own price.
--
-- **Not the game's own `SellPrice`**, which is a different number entirely --
-- Wooden Spear sells for 265 in the files and the wiki has always shown 7.
-- Checked against 80 hand-written pages: 80 agree, and the 22 that can tell the
-- two apart follow the *expanded* materials rather than the direct ingredients.
--
-- Computed here rather than stored, for the reason the recipe totals are not
-- stored: it is the steps read differently, and a second copy is a second thing
-- to keep true.
--
-- A leaf is a step no deeper step follows -- the tree read as a list.
local function craftValue(item)
    local steps = mw.ext.cargo.query(
        'ItemRecipeSteps,ItemData',
        'ItemRecipeSteps.Ordering=Ordering,ItemRecipeSteps.Indent=Indent,' ..
        'ItemRecipeSteps.Quantity=Quantity,ItemData.SellPrice=SellPrice',
        {
            join = 'ItemRecipeSteps.Item=ItemData.InternalName',
            where = 'ItemRecipeSteps.Recipe="' .. item .. '"',
            orderBy = 'ItemRecipeSteps.Ordering',
            limit = '500',
        })
    if #steps == 0 then return nil end
    local total = 0
    for at, one in ipairs(steps) do
        local next_one = steps[at + 1]
        local deeper = next_one ~= nil and
            tonumber(next_one.Indent or 0) > tonumber(one.Indent or 0)
        if not deeper then
            total = total + (tonumber(one.Quantity) or 0) * (tonumber(one.SellPrice) or 0)
        end
    end
    return total
end

local function row(item)
    local where
    if item and item ~= '' then
        where = 'InternalName="' .. item .. '"'
    else
        where = 'NameKey="' .. nameKey(mw.title.getCurrentTitle().text) .. '"'
    end
    local found = mw.ext.cargo.query('ItemData', table.concat(ORDER, ',') .. ',InternalName,Name,SellPrice',
                                     { where = where, limit = '2' })
    return found
end

function p.render(frame)
    local item = frame.args[1] or frame.args.item or ''
    local found = row(item)
    if #found == 0 then
        return '<strong class="error">No ItemData row for ' ..
            (item ~= '' and item or mw.title.getCurrentTitle().text) ..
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
    local call = { '{{InfoItem' }
    local given = {}
    for _, column in ipairs(ORDER) do
        local value = one[column]
        local argument = ARGUMENT[column]
        -- A zero is left out, not passed as 0. `ItemData` stores it because a
        -- helmet with 0 weapon power has weapon power and it is zero -- but
        -- {{InfoItem}} draws a row for every argument it is given, and an
        -- editor writing the page by hand simply omitted the zeroes. Passing
        -- them adds `Weapon Power 0`, `Agility 0`, `Defence 0` to boxes that
        -- have never shown them.
        --
        -- `given` is what makes the order above matter: `LevelReqToEquip` and
        -- `Level` both fill `level`, and the first one an item has wins.
        if value ~= nil and value ~= '' and value ~= '0' and not given[argument] then
            given[argument] = true
            call[#call + 1] = '|' .. argument .. '=' .. value
        end
    end
    -- `hascard` draws the Card Info panel, and the card that depicts this item
    -- is the one whose `Monster` is its internal name -- the game files a
    -- resource's card against the resource.
    local cards = mw.ext.cargo.query('CardData', 'Item',
                                     { where = 'Monster="' .. one.InternalName .. '"', limit = '1' })
    if #cards > 0 then
        call[#call + 1] = '|hascard=yes'
    end
    -- The price a reader sees: the craft value where the item is craftable,
    -- and the game's own where it is not.
    local price = craftValue(one.InternalName) or tonumber(one.SellPrice)
    if price ~= nil and price ~= 0 then
        call[#call + 1] = '|sellprice=' .. string.format('%d', price)
    end

    -- A statue's bonus sentence. It is `StatueData.Effect` with the game's `@`
    -- taken out: the mark is where the running game writes your own total, and
    -- the wiki has always printed the words without it -- `@Base Defence` is
    -- shown as `Base Defence`.
    local statue = mw.ext.cargo.query('StatueData', 'Effect',
                                      { where = 'Item="' .. one.InternalName .. '"', limit = '1' })
    if #statue > 0 and statue[1].Effect ~= '' then
        call[#call + 1] = '|bonus=' .. (statue[1].Effect:gsub('@', ''))
    end

    -- The set is a second table, and a query per page is cheaper than carrying
    -- a column on every item that 2,041 of them leave empty.
    local sets = mw.ext.cargo.query('ItemSets', 'SetName',
                                    { where = 'Item="' .. one.InternalName .. '"', limit = '1' })
    if #sets > 0 and sets[1].SetName ~= '' then
        call[#call + 1] = '|setname=' .. sets[1].SetName
    end
    call[#call + 1] = '|notes=' .. (frame.args.notes or '')
    call[#call + 1] = '}}'
    return frame:preprocess(table.concat(call))
end

return p
