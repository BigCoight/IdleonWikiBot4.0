-- Rows of the wiki's own item tables, from the item data IdleonWikiBot writes.
--
-- Replaces the cargo queries on the retired Items, ItemSources and
-- Fishing_Accessories tables, which the item pages no longer fill: the same
-- filters run on ItemData, and each item is passed to the page's own row
-- template under the field names those queries gave it. An item the Slab does
-- not list (the engine's Coins and Exp, test and retired weapons, placeholders)
-- is left out. This module is safe to edit -- it is presentation.
--
-- p.rows  {{#invoke:ItemRows|rows|template=InfoItem/Toolrow|type=Pickaxe|obtainable=yes}}
--
--   template=    the row template, called once per item
--   type=        the item types, comma-separated (ItemData's Type)
--   name=        only these items; exclude= not these (comma-separated names)
--   include=     items to list though the Slab does not and no source gives (a character's
--                starting tools); their Source is a dash, not Unobtainable
--   has=, lacks= text the name must all contain / none contain (comma-separated, any case)
--   misc=        text the item's first misc bonus contains
--   defence=     the item's Defence (a keychain's tier: 1, 3 or 10)
--   set=         the item's set (ItemSets)
--   obtainable=  yes: something gives it out; no: nothing does (Module:ItemSources)
--   quest=       yes: a quest uses it; no: none does (ItemUses)
--   order=       name, or slab (the Slab's order, the default)
--   itemarg=     the argument the item's name goes in (default Name)
--   arg_<X>=     a fixed value passed as <X> to every row
--   default=     what to write when no item matches
--   intro=, outro= written before and after the rows, only when some item matches
--
-- Each row gets Name, Image, type, level, class, rarity (a number, for
-- sorting), weaponpower, skillpower, skill, speed, str, agi, wis, luck,
-- defence, reach, misc, misc2, upgrade, charge, sellprice, setname, quest,
-- source, and for a fishing accessory depth1-depth4, fishingexp,
-- fishingspeed and fishingpower.

local V = require('Module:Values')
local PerLevel = require('Module:PerLevel')
local Cards = require('Module:CardTable')
local Sources = require('Module:ItemSources')

local p = {}

local FIELDS = 'InternalName,Name,Type,SlabOrder,ItemClass,Level,LevelReqToEquip,Rarity,WeaponPower,SkillPower,' ..
    'Skill,Speed,Strength,Agility,Wisdom,Luck,Defence,Reach,Misc1,Misc2,UpgradeSlotsLeft,MaxCharge,SellPrice'
-- The rarities in the order the old Items table numbered them, for sorting.
local RARITY = { Bronze = 1, Silver = 2, Golden = 3, Gold = 3, Platinum = 4, Dementia = 5, Void = 6, Lustre = 7, Dreadlo = 8 }

local function list(text)
    local out = {}
    for one in mw.text.gsplit(text or '', ',', true) do
        one = mw.text.trim(one)
        if one ~= '' then out[#out + 1] = one end
    end
    return out
end

local function quoted(values)
    local out = {}
    for _, one in ipairs(values) do out[#out + 1] = '"' .. (one:gsub('"', '\\"')) .. '"' end
    return table.concat(out, ',')
end

local blank = V.blank

local function contains(text, part)
    return mw.ustring.find(mw.ustring.lower(text or ''), mw.ustring.lower(part), 1, true) ~= nil
end

--- A quest as ItemUses names it, "NPC: Quest", linked to its NPC's section.
local function questLink(reference)
    local npc, quest = mw.ustring.match(reference, '^(.-): (.+)$')
    if not npc then return reference end
    return '[[' .. npc .. '#' .. quest .. '|' .. reference .. ']]'
end

local function byItem(tables, fields, where)
    local out = {}
    for _, row in ipairs(mw.ext.cargo.query(tables, fields, { where = where, limit = 5000 })) do
        out[row.Item] = out[row.Item] or {}
        table.insert(out[row.Item], row)
    end
    return out
end

function p.rows(frame)
    local args = frame.args
    local where = {}
    local types = list(args.type)
    if #types > 0 then where[#where + 1] = 'Type IN (' .. quoted(types) .. ')' end
    local names = list(args.name)
    if #names > 0 then where[#where + 1] = 'Name IN (' .. quoted(names) .. ')' end
    if not blank(args.defence) then where[#where + 1] = 'Defence=' .. string.format('%d', tonumber(args.defence) or 0) end
    if #where == 0 then return '<strong class="error">Module:ItemRows: give type= or name=</strong>' end
    local include = list(args.include)
    local included = {}
    for _, one in ipairs(include) do included[one] = true end
    where[#where + 1] = #include > 0 and ('(SlabOrder IS NOT NULL OR Name IN (' .. quoted(include) .. '))')
        or 'SlabOrder IS NOT NULL'
    local found = mw.ext.cargo.query('ItemData', FIELDS, {
        where = table.concat(where, ' AND '),
        orderBy = args.order == 'name' and 'Name' or 'SlabOrder, Name', limit = 5000 })
    local exclude = {}
    for _, one in ipairs(list(args.exclude)) do exclude[one] = true end
    local items, internals = {}, {}
    for _, row in ipairs(found) do
        row.Name = mw.text.decode(row.Name or '')
        local keep = not exclude[row.Name]
        for _, part in ipairs(list(args.has)) do keep = keep and contains(row.Name, part) end
        for _, part in ipairs(list(args.lacks)) do keep = keep and not contains(row.Name, part) end
        if not blank(args.misc) then keep = keep and contains(row.Misc1, args.misc) end
        if keep then
            items[#items + 1] = row
            internals[#internals + 1] = row.InternalName
        end
    end
    if #items == 0 then return args.default or '' end
    local inList = 'Item IN (' .. quoted(internals) .. ')'
    local sets = byItem('ItemSets', 'Item,SetName', inList)
    local quests = byItem('ItemUses', 'Item,Reference', 'Kind="Quest" AND ' .. inList)
    local fishing = byItem('FishingToolkits', 'Item,Depth1,Depth2,Depth3,Depth4,FishingExp,FishingSpeed,FishingPower', inList)
    local wanted = {}
    for _, row in ipairs(items) do wanted[#wanted + 1] = { internal = row.InternalName, name = row.Name } end
    local said, known = Sources.bulk(wanted)
    local fixed = {}
    for key, value in pairs(args) do
        local name = type(key) == 'string' and key:match('^arg_(.+)$')
        if name then fixed[name] = value end
    end
    local out = {}
    for _, row in ipairs(items) do
        local internal = row.InternalName
        local quest = {}
        for _, use in ipairs(quests[internal] or {}) do quest[#quest + 1] = questLink(mw.text.decode(use.Reference)) end
        local set = (sets[internal] or {})[1]
        local keep = true
        -- A named item is listed whatever the filters say.
        if args.obtainable == 'yes' then keep = known[internal] == true end
        if args.obtainable == 'no' then keep = known[internal] ~= true end
        if args.quest == 'yes' then keep = keep and #quest > 0 end
        if args.quest == 'no' then keep = keep and #quest == 0 end
        if not blank(args.set) then keep = keep and set ~= nil and set.SetName == args.set end
        if included[row.Name] then keep = true end
        if keep then
            local level = not blank(row.LevelReqToEquip) and row.LevelReqToEquip or row.Level
            local cells = {
                Name = row.Name, Image = '[[File:' .. row.Name .. '.png]]', type = row.Type or '',
                level = blank(level) and '' or level, class = row.ItemClass or '',
                rarity = string.format('%d', RARITY[row.Rarity or ''] or 0), weaponpower = row.WeaponPower or '',
                skillpower = row.SkillPower or '', skill = row.Skill or '', speed = row.Speed or '',
                str = row.Strength or '', agi = row.Agility or '', wis = row.Wisdom or '', luck = row.Luck or '',
                defence = row.Defence or '', reach = row.Reach or '', misc = row.Misc1 or '',
                misc2 = blank(row.Misc2) and 'Null' or row.Misc2, upgrade = row.UpgradeSlotsLeft or '',
                charge = row.MaxCharge or '', sellprice = row.SellPrice or '', setname = set and set.SetName or '',
                quest = table.concat(quest, '<br>'),
                source = (said[internal] or '') ~= '' and said[internal] or (included[row.Name] and '&mdash;' or 'Unobtainable'),
            }
            local fish = (fishing[internal] or {})[1]
            if fish then
                cells.depth1, cells.depth2, cells.depth3, cells.depth4 = fish.Depth1, fish.Depth2, fish.Depth3, fish.Depth4
                cells.fishingexp, cells.fishingspeed, cells.fishingpower = fish.FishingExp, fish.FishingSpeed, fish.FishingPower
            end
            if not blank(args.itemarg) and args.itemarg ~= 'Name' then cells[args.itemarg] = row.Name end
            for name, value in pairs(fixed) do cells[name] = value end
            out[#out + 1] = frame:expandTemplate { title = args.template, args = cells }
        end
    end
    if #out == 0 then return args.default or '' end
    return (args.intro or '') .. table.concat(out) .. (args.outro or '')
end

--- The stamps an item is the material of, by the item's display name: each
--- stamp's name and its bonus with the game's `{` taken out (StampData).
function p.stampsUsing(name)
    local item = mw.ext.cargo.query('ItemData', 'InternalName', { where = 'Name="' .. (name:gsub('"', '\\"')) .. '"', limit = 1 })[1]
    if not item then return {} end
    local out = {}
    for _, row in ipairs(mw.ext.cargo.query('StampData,ItemData', 'ItemData.Name=Name,StampData.EffectText=Effect', {
        join = 'StampData.Item=ItemData.InternalName', where = 'StampData.MaterialItem="' .. item.InternalName .. '"',
        orderBy = 'ItemData.Name', limit = 200 })) do
        out[#out + 1] = { name = mw.text.decode(row.Name or ''), bonus = ((row.Effect or ''):gsub('[{}@]', '')) }
    end
    return out
end

-- p.stampRows  {{#invoke:ItemRows|stampRows|item=Copper Ore|template=Usedin/row}}
--
-- The stamps the item is the material of, each passed to template= as Icon,
-- Name, Quantity (Lots), Source (Stamps) and TooltipString (the bonus), as the
-- old Stamps query gave Template:Usedin/print.
function p.stampRows(frame)
    local out = {}
    for _, one in ipairs(p.stampsUsing(frame.args.item or mw.title.getCurrentTitle().text)) do
        out[#out + 1] = frame:expandTemplate { title = frame.args.template, args = {
            Icon = one.name, Name = '[[' .. one.name .. ']]', Quantity = 'Lots', Source = 'Stamps', TooltipString = one.bonus,
        } }
    end
    return table.concat(out)
end

-- p.cards  {{#invoke:ItemRows|cards|template=InfoCard/row|effect=Total Drop Rate}}
--
-- The cards whose effect contains effect=, in the game's card order, each passed
-- to template= as Name, effect, bonus, reqtier and dropchance (CardData). Takes
-- default=, intro= and outro= as p.rows does.
function p.cards(frame)
    local args = frame.args
    local where = {}
    if not blank(args.effect) then where[#where + 1] = 'CardData.Effect LIKE "%' .. (args.effect:gsub('"', '\\"')) .. '%"' end
    if #where == 0 then return '<strong class="error">Module:ItemRows: give effect=</strong>' end
    local out = {}
    for _, row in ipairs(mw.ext.cargo.query('CardData,ItemData',
        'ItemData.Name=Name,CardData.Effect=Effect,CardData.Bonus=Bonus,CardData.TierRequirement=TierRequirement,' ..
        'CardData.DropChance=DropChance', {
            join = 'CardData.Item=ItemData.InternalName', where = table.concat(where, ' AND '),
            orderBy = 'CardData.Ordering', limit = 5000 })) do
        -- The effect's { is the card's bonus, so much per tier.
        local per = tonumber(row.Bonus)
        local effect = tostring(row.Effect or '')
        if per then
            effect = effect:gsub('{', function() return PerLevel.text({ kind = 'add', per = per, counter = 'tier' }) end)
        end
        local name = mw.text.decode(row.Name or '')
        local note = Cards.capNote(name)
        if note then effect = effect .. '<br>' .. frame:preprocess(note) end
        out[#out + 1] = frame:expandTemplate { title = args.template, args = {
            Name = name, effect = effect, bonus = row.Bonus or '',
            reqtier = row.TierRequirement or '', dropchance = row.DropChance or '',
        } }
    end
    if #out == 0 then return args.default or '' end
    return (args.intro or '') .. table.concat(out) .. (args.outro or '')
end

return p
