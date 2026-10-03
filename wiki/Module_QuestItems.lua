-- The Quest Items page's tables, from the Cargo tables IdleonWikiBot writes.
--
-- Every quest item in the Slab (ItemData, Type "Quest Item"), in Slab order: its
-- picture, the quests that use it (ItemUses), its sell price and its sources
-- (Module:ItemSources). A quest item the Slab does not list is a placeholder the
-- game keeps and is left out. This module is safe to edit -- it is presentation.
--
-- p.list        quest items: quest=yes (a quest uses it) or no; has= and lacks=
--               are comma-separated text the name must all contain / none contain
-- p.components  the quest items an anvil recipe costs, recipe= text its item
--               contains (a world's NPC token recipes): Used In is the recipe

local T = require('Module:GameTable')
local Sources = require('Module:ItemSources')

local p = {}

local items
--- Every quest item in the Slab, in Slab order, with the quests that use it.
local function questItems()
    if items then return items end
    items = {}
    local quests = {}
    for _, row in ipairs(mw.ext.cargo.query('ItemUses,ItemData', 'ItemUses.Item=Item,ItemUses.Reference=Reference', {
        join = 'ItemUses.Item=ItemData.InternalName',
        where = 'ItemUses.Kind="Quest" AND ItemData.Type="Quest Item"', limit = 2000 })) do
        quests[row.Item] = quests[row.Item] or {}
        table.insert(quests[row.Item], mw.text.decode(row.Reference))
    end
    for _, row in ipairs(mw.ext.cargo.query('ItemData', 'Name,InternalName,SellPrice,SlabOrder', {
        where = 'Type="Quest Item" AND SlabOrder IS NOT NULL', orderBy = 'SlabOrder', limit = 2000 })) do
        items[#items + 1] = { name = mw.text.decode(row.Name), internal = row.InternalName,
            price = tonumber(row.SellPrice), quests = quests[row.InternalName] or {} }
    end
    return items
end

local function words(text)
    local out = {}
    for one in mw.text.gsplit(text or '', ',', true) do
        one = mw.text.trim(one)
        if one ~= '' then out[#out + 1] = one end
    end
    return out
end

local function contains(name, text)
    return mw.ustring.find(name, text, 1, true) ~= nil
end

--- A quest as ItemUses names it, "NPC: Quest", linked to its NPC's section.
local function questLink(reference)
    local npc, quest = mw.ustring.match(reference, '^(.-): (.+)$')
    if not npc then return reference end
    return '[[' .. npc .. '#' .. quest .. '|' .. reference .. ']]'
end

local function cells(one, used)
    return {
        name = '[[' .. one.name .. ']]', image = '[[File:' .. one.name .. '.png|link=' .. one.name .. ']]',
        used = used, price = one.price and ('{{Coindisplay|' .. string.format('%d', one.price) .. '}}') or '',
        source = Sources.summary(one.internal, one.name),
    }
end

local function draw(frame, name, caption, head, rows)
    return T.draw(frame, { name = name, caption = caption, class = 'wikitable sortable mw-collapsible', rows = rows,
        columns = { { id = 'name', head = 'Name' }, { id = 'image', head = 'Image', align = 'center' },
            { id = 'used', head = head }, { id = 'price', head = 'Sell Price', align = 'center' },
            { id = 'source', head = 'Source' } } })
end

function p.list(frame)
    local args = frame.args
    local has, lacks = words(args.has), words(args.lacks)
    local rows = {}
    for _, one in ipairs(questItems()) do
        local keep = (args.quest ~= 'yes' or #one.quests > 0) and (args.quest ~= 'no' or #one.quests == 0)
        for _, text in ipairs(has) do keep = keep and contains(one.name, text) end
        for _, text in ipairs(lacks) do keep = keep and not contains(one.name, text) end
        if keep then
            local used = {}
            for _, reference in ipairs(one.quests) do used[#used + 1] = questLink(reference) end
            rows[#rows + 1] = { key = one.name, cells = cells(one, table.concat(used, '<br>')) }
        end
    end
    return draw(frame, args.name or 'list', args.caption, 'Quest', rows)
end

function p.components(frame)
    local recipe = frame.args.recipe or ''
    local Anvil = require('Module:Anvil')
    local rows = {}
    for _, one in ipairs(questItems()) do
        local used = {}
        for _, use in ipairs(Anvil.usedIn(one.name)) do
            if contains(use.item, recipe) then used[#used + 1] = '{{ItemDisplay|' .. use.item .. '}}' end
        end
        if #used > 0 then rows[#rows + 1] = { key = one.name, cells = cells(one, table.concat(used, '<br>')) } end
    end
    return draw(frame, frame.args.name or 'components', frame.args.caption, 'Used In', rows)
end

return p
