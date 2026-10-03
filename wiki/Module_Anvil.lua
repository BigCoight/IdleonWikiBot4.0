-- Draws the anvil's recipes from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Anvil/data.json and is written by the bot from the
-- game's own lists and code. Do not edit that page: the next run replaces it.
-- This module is safe to edit -- it is presentation.
--
-- p.picker      the row of tab pictures, each linking to its tab's page
-- p.tab         one tab's recipes (tab=, or the number in the page's title):
--               item, EXP, Smithing level, costs and where the recipe is unlocked
-- p.itemDisplay an item's recipe for its page, through {{ForgeSlot/itemdisplay}} (item=)
-- p.forgeRows  {{ForgeSlot/row}} for each recipe whose item contains match=,
--               in tab order (the Smithing page's anvil tab recipes)
-- p.eachItem   a template once per recipe item, its name as Item= (Data:RecipeDetails)
-- p.componentRows  the items recipes cost, as rows of a template: recipe= and
--               component= are text the recipe's and the cost's names contain;
--               each row gets Name, Image, quest (the recipe's item), sellprice
--               and source, in Slab order (Quest Items' token components)
-- p.smithed     (Lua) whether an item has an anvil recipe
-- p.recipeFrom  (Lua) an item's recipe sources as plain links, '' where none is known
-- p.usedIn      (Lua) the recipes that cost an item: { {item=, quantity=}, ... }, by item
-- p.costs       (Lua) every recipe's costs by item: { [item] = { {item=, quantity=} } }

local data = mw.loadJsonData('Module:Anvil/data.json')
local T = require('Module:GameTable')

local p = {}

-- The Tasks page of each world, by the game's world number from 0.
local WORLDS = { [0] = 'Blunder Hills', 'Yum Yum Desert', 'Frostbite Tundra', 'Hyperion Nebula',
    "Smolderin' Plateau", 'Spirited Valley', 'Shimmerfin Deep' }

local function world(n)
    return WORLDS[n] or ('World ' .. string.format('%d', n + 1))
end

-- Whether a page exists, asked once per name.
local exists = {}
local function linked(name)
    if exists[name] == nil then
        local title = mw.title.new(name)
        exists[name] = title ~= nil and title.exists
    end
    return exists[name] and ('[[' .. name .. ']]') or name
end

--- One way a recipe is unlocked, as wikitext. Plain is links and text only, for a
--- caller whose output is not preprocessed: no templates.
local function from(one, plain)
    local kind = one.kind
    if kind == 'Monster' then
        -- A chest or a boss phase has no page of its own.
        return linked(one.name)
    elseif kind == 'Table' then
        local monsters = {}
        for _, name in ipairs(one.monsters) do monsters[#monsters + 1] = name end
        if plain then return '[[' .. one.name .. ']]' end
        return '{{Tooltip|' .. table.concat(monsters, ', ') .. '|[[' .. one.name .. ']]|nocolor=true|nospace=1}}'
    elseif kind == 'TaskUnlock' then
        return '[[Tasks/Unlocks|' .. world(one.world) .. ' Task Unlocks]]'
    elseif kind == 'MeritShop' then
        return '[[Tasks/' .. world(one.world) .. '#Merit_Shop|' .. world(one.world) .. ' Merit Shop]] (purchase ' ..
            string.format('%d', one.order) .. ')'
    elseif kind == 'Quest' then
        return '[[' .. one.npc .. '#' .. one.quest .. '|' .. one.quest .. ']]'
    elseif kind == 'Item' then
        if plain then return '[[' .. one.name .. ']]' end
        return '{{ItemDisplay|' .. one.name .. '}} ' .. T.chance(one.chance)
    elseif kind == 'Equinox' then
        return '[[Equinox|Equinox Dream ' .. string.format('%d', one.order) .. ']]'
    end
    return ''
end

local function sources(recipe, plain)
    local out = {}
    for _, one in ipairs(recipe['from']) do out[#out + 1] = from(one, plain) end
    return table.concat(out, ', ')
end

local byItem
local function recipesByItem()
    if byItem then return byItem end
    byItem = {}
    for _, tab in ipairs(data.tabs) do
        for _, recipe in ipairs(tab.recipes) do
            byItem[recipe.item] = byItem[recipe.item] or {}
            table.insert(byItem[recipe.item], { recipe = recipe, tab = tab.tab })
        end
    end
    return byItem
end

function p.smithed(item)
    return recipesByItem()[item] ~= nil
end

function p.recipeFrom(item)
    local out = {}
    for _, one in ipairs(recipesByItem()[item] or {}) do
        local text = sources(one.recipe, true)
        if text ~= '' then out[#out + 1] = text end
    end
    return table.concat(out, ', ')
end

function p.usedIn(item)
    local out = {}
    for _, tab in ipairs(data.tabs) do
        for _, recipe in ipairs(tab.recipes) do
            for _, cost in ipairs(recipe.costs) do
                if cost.item == item then out[#out + 1] = { item = recipe.item, quantity = cost.quantity } end
            end
        end
    end
    table.sort(out, function(x, y) return x.item < y.item end)
    return out
end

function p.itemDisplay(frame)
    local item = frame.args.item or mw.title.getCurrentTitle().text
    local out = {}
    for _, one in ipairs(recipesByItem()[item] or {}) do
        local recipe = one.recipe
        local args = {
            anvtab = 'Anvil Tab ' .. string.format('%d', one.tab), expgiven = recipe.exp,
            craftnum = recipe.craft, levelreq = recipe.level, recipefrom = sources(recipe),
        }
        for at, cost in ipairs(recipe.costs) do
            args['resource' .. at] = cost.item
            args['quantity' .. at] = cost.quantity
        end
        out[#out + 1] = frame:expandTemplate { title = 'ForgeSlot/itemdisplay', args = args }
    end
    return frame:preprocess(table.concat(out))
end

--- A recipe's fields as {{ForgeSlot}} and its rows name them.
local function forgeArgs(recipe, tab)
    local args = {
        Name = recipe.item, AnvilTab = 'Anvil Tab ' .. string.format('%d', tab), anvtab = 'Anvil Tab ' .. string.format('%d', tab),
        -- {{ForgeSlot/row}} writes Unobtainable for an empty source; a recipe whose
        -- source the bot has not read is left blank instead.
        craftnum = recipe.craft, expgiven = recipe.exp, levelreq = recipe.level,
        recipefrom = sources(recipe) ~= '' and sources(recipe) or '&nbsp;',
    }
    for at, cost in ipairs(recipe.costs) do
        args['resource' .. at] = cost.item
        args['quantity' .. at] = cost.quantity
    end
    return args
end

function p.forgeRows(frame)
    local match = frame.args.match or ''
    local out = {}
    for _, tab in ipairs(data.tabs) do
        for _, recipe in ipairs(tab.recipes) do
            if mw.ustring.find(recipe.item, match, 1, true) then
                out[#out + 1] = frame:expandTemplate { title = 'ForgeSlot/row', args = forgeArgs(recipe, tab.tab) }
            end
        end
    end
    return frame:preprocess(table.concat(out))
end

function p.eachItem(frame)
    local template = frame.args.template
    local items = {}
    for item in pairs(recipesByItem()) do items[#items + 1] = item end
    table.sort(items)
    local out = {}
    for _, item in ipairs(items) do out[#out + 1] = frame:expandTemplate { title = template, args = { Item = item } } end
    return table.concat(out)
end

function p.componentRows(frame)
    local recipeHas, componentHas = frame.args.recipe or '', frame.args.component or ''
    local template = frame.args.template or 'InfoItem/Questitemrow'
    local Sources = require('Module:ItemSources')
    local rows, seen = {}, {}
    for _, tab in ipairs(data.tabs) do
        for _, recipe in ipairs(tab.recipes) do
            if mw.ustring.find(recipe.item, recipeHas, 1, true) then
                for _, cost in ipairs(recipe.costs) do
                    local key = cost.item .. '|' .. recipe.item
                    if mw.ustring.find(cost.item, componentHas, 1, true) and not seen[key] then
                        seen[key] = true
                        local found = mw.ext.cargo.query('ItemData', 'InternalName,SellPrice,SlabOrder',
                            { where = 'Name="' .. cost.item:gsub('"', '\\"') .. '"', limit = 1 })[1] or {}
                        rows[#rows + 1] = { order = tonumber(found.SlabOrder) or math.huge, args = {
                            Name = cost.item, Image = '[[File:' .. cost.item .. '.png]]', quest = recipe.item,
                            sellprice = found.SellPrice or '',
                            source = found.InternalName and Sources.summary(found.InternalName, cost.item) or '',
                        } }
                    end
                end
            end
        end
    end
    table.sort(rows, function(x, y)
        if x.order ~= y.order then return x.order < y.order end
        return x.args.Name < y.args.Name
    end)
    local out = {}
    for _, row in ipairs(rows) do out[#out + 1] = frame:expandTemplate { title = template, args = row.args } end
    return table.concat(out)
end

function p.costs()
    local out = {}
    for item, recipes in pairs(recipesByItem()) do out[item] = recipes[1].recipe.costs end
    return out
end

function p.picker(frame)
    local cells = {}
    for _, tab in ipairs(data.tabs) do
        local n = string.format('%d', tab.tab)
        cells[#cells + 1] = '<td>[[File:Anvil Tab ' .. n .. '.png|50px|link=Smithing/Anvil Tab ' .. n .. ']]</td>'
    end
    return frame:preprocess("<div style='max-width:" .. (#cells * 50 + 20) .. "px; margin:auto; text-align:center;'>" ..
        "<table><tr><td colspan='" .. #cells .. "'><sub><b>Select a Smithing Tab</b></sub></td></tr><tr>" ..
        table.concat(cells) .. '</tr></table></div>')
end

function p.tab(frame)
    local n = tonumber(frame.args.tab) or tonumber(mw.ustring.match(mw.title.getCurrentTitle().text, '(%d+)$'))
    local tab
    for _, one in ipairs(data.tabs) do
        if one.tab == n then tab = one end
    end
    if not tab then
        return '<strong class="error">Module:Anvil: no anvil tab ' .. mw.text.nowiki(tostring(frame.args.tab or '')) .. '</strong>'
    end
    local rows = {}
    for _, recipe in ipairs(tab.recipes) do
        local cells = {
            craft = string.format('%d', recipe.craft), item = '{{ItemDisplay|' .. recipe.item .. '}}',
            exp = T.amount(recipe.exp), level = string.format('%d', recipe.level), from = sources(recipe),
        }
        for at, cost in ipairs(recipe.costs) do
            cells['cost' .. at] = '{{ItemDisplay|' .. cost.item .. '}} ' .. T.amount(cost.quantity)
        end
        rows[#rows + 1] = { key = recipe.item, cells = cells }
    end
    return T.draw(frame, { name = 'tab' .. string.format('%d', n), class = 'wikitable sortable mw-collapsible stickyHeader',
        caption = '[[File:' .. tab.tier .. ' Tier.png|300px]]', rows = rows, columns = {
            { id = 'craft', head = '#', align = 'center' }, { id = 'item', head = 'Item' }, { id = 'exp', head = 'Exp' },
            { id = 'level', head = '[[File:Smithing.png|25px|link=Smithing]]LV', align = 'center' },
            { id = 'cost1', head = 'Resource 1' }, { id = 'cost2', head = 'Resource 2' },
            { id = 'cost3', head = 'Resource 3' }, { id = 'cost4', head = 'Resource 4' },
            { id = 'from', head = 'Recipe From' } } })
end

return p
