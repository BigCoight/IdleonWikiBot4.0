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

--- One way a recipe is unlocked, as wikitext that says what it is. Plain is
--- links and text only, for a caller whose output is not preprocessed: no
--- templates. A monster's drop is written by `sources`, which groups them.
local function from(one, plain)
    local kind = one.kind
    if kind == 'Table' then
        if plain then return 'Drop table: [[' .. one.name .. ']]' end
        local monsters = {}
        for _, name in ipairs(one.monsters) do monsters[#monsters + 1] = name end
        return 'Drop table: {{Tooltip|' .. table.concat(monsters, ', ') .. '|[[' .. one.name .. ']]|nocolor=true|nospace=1}}'
    elseif kind == 'TaskUnlock' then
        return '[[Tasks/Unlocks|' .. world(one.world) .. ' Task Unlocks]]'
    elseif kind == 'MeritShop' then
        return '[[Tasks/' .. world(one.world) .. '#Merit_Shop|' .. world(one.world) .. ' Merit Shop]] (purchase ' ..
            string.format('%d', one.order) .. ')'
    elseif kind == 'Quest' then
        return 'Quest: [[' .. one.npc .. '#' .. one.quest .. '|' .. one.quest .. ']]'
    elseif kind == 'Item' then
        if plain then return 'Using [[' .. one.name .. ']]' end
        return 'Using {{ItemDisplay|' .. one.name .. '}} ' .. T.chance(one.chance)
    elseif kind == 'Equinox' then
        return '[[Equinox|Equinox Dream ' .. string.format('%d', one.order) .. ']]'
    elseif kind == 'Start' then
        return 'Start of the tab'
    elseif kind == 'Crafting' then
        if plain then return 'Crafting [[' .. one.name .. ']]' end
        return 'Crafting {{ItemDisplay|' .. one.name .. '}}'
    elseif kind == 'Achievement' then
        -- The Achievements page is a tab per world.
        local tab = (one.world or '') ~= '' and ('#tabber-' .. one.world:gsub(' ', '_')) or ''
        return 'Achievement: [[Achievements' .. tab .. '|' .. one.name .. ']]'
    elseif kind == 'Map' then
        return 'Entering [[' .. one.name .. ']]'
    end
    return ''
end

--- Every way a recipe is unlocked: the monsters that drop it as one "Dropped by"
--- entry, then the rest, comma-separated.
local function sources(recipe, plain)
    local monsters, rest = {}, {}
    for _, one in ipairs(recipe['from']) do
        if one.kind == 'Monster' then
            -- A chest or a boss phase has no page of its own.
            monsters[#monsters + 1] = linked(one.name)
        else
            rest[#rest + 1] = from(one, plain)
        end
    end
    local out = {}
    if #monsters > 0 then out[1] = 'Dropped by ' .. table.concat(monsters, ', ') end
    for _, text in ipairs(rest) do out[#out + 1] = text end
    return table.concat(out, '; ')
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

function p.costs()
    local out = {}
    for item, recipes in pairs(recipesByItem()) do out[item] = recipes[1].recipe.costs end
    return out
end

function p.picker(frame)
    local links = {}
    for _, tab in ipairs(data.tabs) do
        local n = string.format('%d', tab.tab)
        links[#links + 1] = '[[File:Anvil Tab ' .. n .. '.png|50px|link=Smithing/Anvil Tab ' .. n .. ']]'
    end
    -- A row of links, not a table: the tab pictures, centred under their label.
    return frame:preprocess("<div style='margin:auto; text-align:center;'><sub><b>Select a Smithing Tab</b></sub><br>" ..
        table.concat(links, ' ') .. '</div>')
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
        local costs = {}
        for _, cost in ipairs(recipe.costs) do
            costs[#costs + 1] = '{{ItemDisplay|' .. cost.item .. '}} ' .. T.amount(cost.quantity)
        end
        rows[#rows + 1] = { key = recipe.item, cells = {
            craft = string.format('%d', recipe.craft), item = '{{ItemDisplay|' .. recipe.item .. '}}',
            exp = T.amount(recipe.exp), level = string.format('%d', recipe.level),
            recipe = table.concat(costs, '<br>'), from = sources(recipe),
        } }
    end
    -- Cards: the item, its number, EXP and level as fields; the recipe is the
    -- card's text, and where it is unlocked a labelled line under it.
    return T.draw(frame, { name = 'tab' .. string.format('%d', n), form = 'upgrade',
        class = 'wikitable sortable mw-collapsible',
        caption = '[[File:' .. tab.tier .. ' Tier.png|300px]]', rows = rows, columns = {
            { id = 'item', head = 'Item', role = 'plain' }, { id = 'craft', head = '#', align = 'center' },
            { id = 'exp', head = 'Exp' }, { id = 'level', head = '[[File:Smithing.png|25px|link=Smithing]]LV', align = 'center' },
            { id = 'recipe', head = 'Recipe', role = 'long' }, { id = 'from', head = 'Recipe From', role = 'long' } } })
end

return p
