-- Module:Anvil: lays out the tables of Module:Anvil/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Anvil|<table>}}. The tables: tab.

local T = require('Module:GameTable')

local layout = {}

layout.tab = {
    caption = '[[File:{tier} Tier.png|300px]]',
    form = 'upgrade',
    class_name = 'wikitable sortable mw-collapsible',
    columns = {
        { kind = 'item', head = 'Item', id = 'item', field = 'item', role = 'plain' },
        { kind = 'number', head = '#', id = 'craft', field = 'craft', align = 'center', format = '%d' },
        { kind = 'amount', head = 'Exp', id = 'exp', field = 'exp' },
        {
            kind = 'number',
            head = '[[File:Smithing.png|25px|link=Smithing]]LV',
            id = 'level',
            field = 'level',
            align = 'center',
            format = '%d',
        },
        {
            kind = 'list',
            head = 'Recipe',
            id = 'recipe',
            field = 'costs',
            role = 'long',
            each = {
                kind = 'amount',
                field = 'quantity',
                after = 'x ',
                ['then'] = {
                    {
                        kind = 'template',
                        id = 'itemdisplay',
                        template = 'ItemDisplay',
                        args = { '{item}' },
                        named = {},
                    },
                },
            },
            sep = '<br>',
        },
        {
            kind = 'list',
            head = 'Recipe From',
            id = 'from',
            field = 'monsters',
            before = 'Dropped by ',
            role = 'long',
            each = { kind = 'link', field = 'name', if_exists = true },
            sep = ', ',
            ['then'] = {
                {
                    kind = 'list',
                    field = 'others',
                    before = { field = 'others_before' },
                    each = { kind = 'plain' },
                    sep = '; ',
                },
            },
        },
    },
}

local p = T.subject('Anvil', layout)

-- The module's own functions, drawing no table of the data page.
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
    for _, tab in ipairs(T.rows('Anvil', 'tabs')) do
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

-- shown: the full form (templates), for a caller that preprocesses its output.
function p.recipeFrom(item, shown)
    local out = {}
    for _, one in ipairs(recipesByItem()[item] or {}) do
        local text = sources(one.recipe, not shown)
        if text ~= '' then out[#out + 1] = text end
    end
    return table.concat(out, ', ')
end

function p.usedIn(item)
    local out = {}
    for _, tab in ipairs(T.rows('Anvil', 'tabs')) do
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
    for _, tab in ipairs(T.rows('Anvil', 'tabs')) do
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
    for _, tab in ipairs(T.rows('Anvil', 'tabs')) do
        local n = string.format('%d', tab.tab)
        links[#links + 1] = '[[File:Anvil Tab ' .. n .. '.png|50px|link=Smithing/Anvil Tab ' .. n .. ']]'
    end
    -- A row of links, not a table: the tab pictures, centred under their label.
    return frame:preprocess("<div style='margin:auto; text-align:center;'><sub><b>Select a Smithing Tab</b></sub><br>" ..
        table.concat(links, ' ') .. '</div>')
end

return p