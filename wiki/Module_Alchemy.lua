-- Draws the cauldrons' bubbles from the data IdleonWikiBot publishes.
--
-- The data lives in the tables of Module:Alchemy/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
-- The wiki's own facts live on Data:Alchemy Notes (see Template:TableNote).
--
-- p.bubbles     one cauldron's bubbles (cauldron=Power Cauldron ... Kazam Cauldron)
--               as {{Bubble}} cards, which calculate a bubble's bonus and cost;
--               raw=1 returns the calls unexpanded
-- p.quickLook   one cauldron's bubbles at a glance: picture, name, materials, bonus
-- p.chart       one cauldron's bubbles with their bonus at the levels of `levels`
--               (a comma list; 25 to 100,000 by default): what each bubble gives
--               as it is levelled
-- p.charge      what a cauldron's next bubble needs, by bubbles unlocked
-- p.shop        one Liquid Shop's purchases (shop=1 or 2)
-- p.shopCosts   one purchase's price as it is bought again (item=<name>,
--               count=<purchases>; group=1 joins purchases of one price)
-- p.shopOdds    what a random purchase gives, and the chance of each (item=<name>)
-- p.vials       the vials: the item that finds each, the roll it needs, its
--               liquid and bonus (an item's use in a vial is on the item's page)
-- p.vialLevels  what each vial level takes
-- p.sigils      the sigils: charge needed and bonus at each level
-- p.gift        the Level Up Gift's drops

local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = T.subject('Alchemy', {})
local notes

local function reader()
    notes = notes or T.notes('Data:Alchemy Notes')
    return notes
end

-- The liquids by the game's number.
local LIQUIDS = { 'Water Droplets', 'Liquid Nitrogen', 'Trench Seawater', 'Toxic Mercury' }

-- The card's parameters, in the order the calls write them. A TableNote argument
-- named after one replaces it.
local PARAMS = { 'number', 'name', 'bonus', 'material1', 'icon1', 'spice1', 'material2', 'matType', 'baseCost',
    'x1', 'x2', 'func', 'notes' }

local function figure(value)
    return value and string.format('%.10g', value) or ''
end

-- The territory a spice is foraged from, by the spice's number (territory i
-- forages spice i): its name is the wiki's, on Breeding's notes page.
local function territory(id)
    local breeding = mw.loadJsonData('Module:Breeding/data.json')
    local one = breeding.territories[(tonumber(id) or -1) + 1]
    if not one then return nil end
    return (T.notes('Data:Breeding Notes').get('territories', one.group) or {}).territory
end

-- The card's first material and its matType: an item by name, bits (2), a
-- crop by the game's picture (FarmCrop<id>), a spice by its territory, a
-- sailing treasure, Jade or a summoning essence by the wiki's icon.
local function first(need, values)
    if need.kind == 'Liquid' then
        values.material1 = LIQUIDS[tonumber(need.id)]
        return '1'
    elseif need.kind == 'Item' and need.id == 'Bits' then
        values.material1 = need.name
        return '2'
    elseif need.kind == 'Item' and need.name == 'Not Yet' then
        -- The game's name for a material it has not chosen: shown by its id.
        values.icon1 = need.id
    elseif need.kind == 'Item' then
        values.material1 = need.name or need.id
    elseif need.kind == 'Crop' then
        values.icon1 = 'FarmCrop' .. string.format('%.0f', tonumber(need.id))
    elseif need.kind == 'Spice' then
        values.spice1 = territory(need.id)
    elseif need.kind == 'SailTreasure' then
        values.icon1 = 'Sailing Treasure ' .. need.id
    elseif need.kind == 'Jade' then
        values.icon1 = 'Jade Coin'
    elseif need.kind == 'Summon' then
        values.icon1 = 'Summoning Item ' .. string.format('%.0f', tonumber(need.id) + 1)
    end
    return '0'
end

-- A liquid amount as the wiki's {{Liquid}} draws it.
local function liquid(amount, which)
    return T.amount(amount) .. ' {{Liquid|' .. string.format('%.0f', which) .. '}}'
end

function p.charge(frame)
    local rows = {}
    for at, need in ipairs(T.values('Alchemy', 'values').charge) do
        rows[#rows + 1] = { key = tostring(at - 1), cells = { unlocked = tostring(at - 1), need = T.amount(need) } }
    end
    return T.draw(frame, { name = 'charge', class = 'wikitable mw-collapsible', caption = frame.args.caption,
        perRow = tonumber(frame.args.perRow) or 5,
        columns = { { id = 'unlocked', head = 'Unlocked' }, { id = 'need', head = 'Charge needed' } }, rows = rows })
end

-- The shop's purchases are nine to a shop, in the game's order.
local PER_SHOP = 9

-- Purchase n (from 1) is drawn by the game as aShopItems<n - 1>: the wiki's
-- file of that picture, by n. The game leaves the Empty Space purchases blank.
local SHOP_FILES = { 'Mediocre Obols', 'Weak Upg Stone', 'Distilled Water (shop)', 'One Measly Gem', 'Star Book',
    'Exp Balloon', 'Small Donation', 'Decent Obols', 'Talent Point', 'Grand Obols', 'Bargain Tag',
    'Dense Water (shop)', 'A Pair of Gems', false, false, false, false, 'Talent Point 2' }

function p.shop(frame)
    local which = tonumber(frame.args.shop) or 1
    local rows = {}
    for _, one in ipairs(T.rows('Alchemy', 'shop')) do
        if math.floor(one.index / PER_SHOP) + 1 == which then
            local costs = {}
            for _, cost in ipairs(one.costs) do costs[#costs + 1] = liquid(cost.base, cost.liquid) end
            local key = tostring(one.index + 1)
            rows[#rows + 1] = { key = key, cells = {
                image = SHOP_FILES[one.index + 1] and ('[[File:' .. SHOP_FILES[one.index + 1] .. '.png|link=]]') or '',
                name = T.name(one.name), text = T.text(one.text),
                cost = table.concat(costs, '<br>') .. '<br>×' .. string.format('%.10g', one.growth) .. ' each purchase',
            } }
        end
    end
    return T.draw(frame, { name = 'shop' .. which, notes = reader(),
        class = 'wikitable sortable mw-collapsible', caption = frame.args.caption,
        columns = { { id = 'image', head = ' ' }, { id = 'name', head = 'Name' }, { id = 'text', head = 'Description' },
            { id = 'cost', head = 'Base Cost' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

-- A purchase by its name, as the game writes it or as the table shows it.
local function purchase(name)
    local wanted = mw.ustring.lower(mw.text.trim(name or ''))
    for _, one in ipairs(T.rows('Alchemy', 'shop')) do
        if mw.ustring.lower(one.name) == wanted then return one end
    end
    return nil
end

local function round(value)
    return math.floor(value + 0.5)
end

-- The game prices purchase n (from 0) at round(base × growth^n) of each liquid.
function p.shopCosts(frame)
    local one = purchase(frame.args.item)
    if not one then return '<span class="error">No Liquid Shop purchase named ' .. (frame.args.item or '') .. '</span>' end
    local count = tonumber(frame.args.count) or 4
    local prices, totals = {}, {}
    for n = 0, count - 1 do
        local price, total = {}, {}
        for at, cost in ipairs(one.costs) do
            price[at] = round(cost.base * one.growth ^ n)
            total[at] = (n > 0 and totals[n][at] or 0) + price[at]
        end
        prices[n + 1], totals[n + 1] = price, total
    end
    local function written(amounts, divide)
        local out = {}
        for at, cost in ipairs(one.costs) do
            local value = amounts[at] / (divide or 1)
            out[#out + 1] = liquid(math.floor(value * 100 + 0.5) / 100, cost.liquid)
        end
        return table.concat(out, '<br>')
    end
    local rows = {}
    if frame.args.group == '1' then
        local first = 1
        for n = 1, count do
            local last = n == count or table.concat(prices[n + 1], ',') ~= table.concat(prices[n], ',')
            if last then
                rows[#rows + 1] = { key = tostring(first), cells = {
                    number = first == n and tostring(n) or (first .. ' – ' .. n), cost = written(prices[n]) } }
                first = n + 1
            end
        end
        return T.draw(frame, { name = 'costs', form = 'table', class = 'wikitable', caption = frame.args.caption,
            columns = { { id = 'number', head = 'Purchase' }, { id = 'cost', head = 'Cost' } }, rows = rows })
    end
    for n = 1, count do
        rows[#rows + 1] = { key = tostring(n), cells = { number = tostring(n), cost = written(prices[n]),
            total = written(totals[n]), average = written(totals[n], n) } }
    end
    return T.draw(frame, { name = 'costs', form = 'table', class = 'wikitable', caption = frame.args.caption,
        columns = { { id = 'number', head = 'Purchase' }, { id = 'cost', head = 'Cost' },
            { id = 'total', head = 'Cumulative Cost' }, { id = 'average', head = 'Average Cost' } }, rows = rows })
end

function p.shopOdds(frame)
    local one = purchase(frame.args.item)
    if not one or not one.odds then
        return '<span class="error">No random Liquid Shop purchase named ' .. (frame.args.item or '') .. '</span>'
    end
    local rows = {}
    for _, odd in ipairs(one.odds) do
        rows[#rows + 1] = { key = odd.id, cells = {
            image = '[[File:' .. odd.name .. '.png|50px|link=]]', name = '[[' .. odd.name .. ']]',
            chance = T.chance(odd.chance) } }
    end
    return T.draw(frame, { name = 'odds', class = 'wikitable sortable mw-collapsible', caption = frame.args.caption,
        columns = { { id = 'image', head = ' ' }, { id = 'name', head = 'Name' }, { id = 'chance', head = 'Chance' } },
        rows = rows })
end

-- A vial's growth as the game computes it: `add` is x1 per level, `decay`
-- x1 × level ÷ (x2 + level), approaching x1.
local function growth(func, x1, x2)
    if func == 'decay' then
        return '{' .. string.format('%.10g', x1) .. ' × level ÷ (' .. string.format('%.10g', x2) .. ' + level)}'
    end
    return T.perLevel(x1)
end

function p.vials(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Alchemy', 'vials')) do
        local name = T.name(one.name)
        local text = T.text(one.text, { ['{'] = growth(one.func, one.x1, one.x2) })
        -- The editors' note on a vial follows the game's text.
        local note = (reader().get('vials', name) or {}).note
        rows[#rows + 1] = { key = name, attrs = { name = 'id="' .. mw.uri.anchorEncode(name) .. '"' }, cells = {
            name = "'''" .. name .. "'''",
            item = one.itemName and ('{{ItemDisplay|' .. one.itemName .. '}}') or '',
            score = one.score and tostring(one.score) or '',
            liquid = one.liquid and ('{{ItemDisplay|' .. LIQUIDS[one.liquid] .. '}}') or '',
            text = text .. ((note and note ~= '') and ('<br>' .. note) or ''),
        } }
    end
    return T.draw(frame, { name = 'vials', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = 'Name' }, { id = 'item', head = 'Item' }, { id = 'score', head = 'Score+' },
            { id = 'liquid', head = 'Liquid' }, { id = 'text', head = 'Description' } }, rows = rows })
end

function p.vialLevels(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Alchemy', 'vialLevels')) do
        local key = tostring(one.level)
        local first = one.level == 1
        rows[#rows + 1] = { key = key, cells = {
            level = 'Level ' .. key,
            -- The colour's name is the wiki's (colorName on the notes page).
            color = '[[File:Vial-level-' .. key .. '.png|52px|link=]]' ..
                (((reader().get('vialLevels', key) or {}).colorName or '') ~= '' and
                    (' ' .. reader().get('vialLevels', key).colorName) or ''),
            material = first and '&mdash;' or T.amount(one.material),
            liquid = first and '&mdash;' or T.amount(one.liquid),
            totalMaterial = T.amount(one.totalMaterial), totalLiquid = T.amount(one.totalLiquid),
        } }
    end
    return T.draw(frame, { name = 'vialLevels', notes = reader(), caption = frame.args.caption, form = 'upgrade',
        columns = { { id = 'level', head = 'Vial Level' }, { id = 'color', head = '', align = 'center' },
            { id = 'material', head = 'Required Material', align = 'right' },
            { id = 'liquid', head = 'Required Liquid', align = 'right' },
            { id = 'totalMaterial', head = 'Total Materials', align = 'right' },
            { id = 'totalLiquid', head = 'Total Liquid', align = 'right' } }, rows = rows })
end

-- A sigil's five levels, as the wiki names them.
local SIGIL_LEVELS = { 'Unlock', 'Boost', 'Ionized', 'Ethereal', 'Eclectic' }

function p.sigils(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Alchemy', 'sigils')) do
        local name = T.name(one.name)
        local costs, bonuses = {}, {}
        for at, cost in ipairs(one.costs) do
            costs[#costs + 1] = SIGIL_LEVELS[at] .. ': ' .. T.amount(cost)
            bonuses[#bonuses + 1] = string.format('%.10g', one.bonuses[at])
        end
        rows[#rows + 1] = { key = name, cells = {
            name = '{{Icons|' .. name .. ' Alchemy Sigil|text=' .. name .. '}}',
            costs = table.concat(costs, '<br>'),
            effect = T.text(one.text, { ['{'] = '(' .. table.concat(bonuses, '/') .. ')' }),
        } }
    end
    return T.draw(frame, { name = 'sigils', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = 'Sigil Name' },
            { id = 'effect', head = 'Effect (Unlocked/Boosted/Ionized/Ethereal/Eclectic)', role = 'long' },
            { id = 'costs', head = 'Points per Level', role = 'long' } }, rows = rows })
end

-- What a gift band's named conditions say.
local function conditions(band, floor)
    local out = {}
    local when = band.when or {}
    if when.class_level_above then out[#out + 1] = 'Class level above ' .. string.format('%.0f', when.class_level_above) end
    if when.skill then out[#out + 1] = 'When ' .. when.skill .. ' levels up' end
    if when.skill_level_below then
        out[#out + 1] = T.chance(band.below_then - floor) .. ' while the levelled skill is below level ' ..
            string.format('%.0f', when.skill_level_below)
    end
    if when.stamp_unowned then out[#out + 1] = 'Until the stamp is found' end
    if when.gifts_below then
        local instead = {}
        for _, one in ipairs(band.otherwise or {}) do instead[#instead + 1] = '{{ItemDisplay|' .. one.name .. '}}' end
        out[#out + 1] = 'The first ' .. string.format('%.0f', when.gifts_below) .. ' gifts of the day' ..
            (#instead > 0 and ('; after that ' .. table.concat(instead, ' or ')) or '')
    end
    if band.pick == 'random' then out[#out + 1] = 'One of them, alike' end
    if band.pick == 'class_level' then
        out[#out + 1] = 'One tier per ' .. string.format('%.0f', band.per) .. ' class levels'
    end
    return table.concat(out, '<br>')
end

-- Each band gives its items on a roll below its threshold and above the band
-- before; a band split into bands passes its conditions to each.
function p.gift(frame)
    local rows = {}
    local function add(bands, floor, top, inherited)
        local wider
        for _, band in ipairs(bands) do
            local upper = band.below or top
            local own = conditions(band, floor)
            -- The band before reached further while its condition held: this
            -- one starts there then.
            if wider then
                local narrower = T.chance(math.max(0, upper - wider.below_then)) ..
                    ' while the levelled skill is below level ' .. string.format('%.0f', wider.when.skill_level_below)
                own = own ~= '' and (own .. '<br>' .. narrower) or narrower
            end
            wider = (band.when or {}).skill_level_below and band or nil
            if inherited ~= '' then own = own ~= '' and (own .. '<br>' .. inherited) or inherited end
            if band.bands then
                add(band.bands, floor, upper, own)
            else
                local names = {}
                for _, item in ipairs(band.items) do names[#names + 1] = '{{ItemDisplay|' .. item.name .. '}}' end
                local first = band.items[1] or {}
                rows[#rows + 1] = { key = first.id or '', cells = {
                    type = first.type or '', name = table.concat(names, ' or '),
                    chance = T.chance(upper - floor), condition = own } }
            end
            floor = upper
        end
    end
    add(T.values('Alchemy', 'values').gift.bands, 0, 1, '')
    rows[#rows + 1] = { key = T.values('Alchemy', 'values').gift.also.id, cells = { type = '', name = '{{ItemDisplay|' .. T.values('Alchemy', 'values').gift.also.name .. '}}',
        chance = 'Every gift', condition = 'While ' .. T.values('Alchemy', 'values').gift.quest .. ' is unfinished' } }
    return T.draw(frame, { name = 'gift', notes = reader(),
        class = 'wikitable sortable mw-collapsible', caption = frame.args.caption,
        columns = { { id = 'type', head = 'Type' }, { id = 'name', head = 'Name' }, { id = 'chance', head = 'Chance' },
            { id = 'condition', head = 'Condition' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

-- A bubble's text with its `$` settled: the words the game writes there (a
-- TOOLS bubble's tools), or, where the game reads the player, "Total bonus: $"
-- dropped (it only reports the player's total) and any other `$` left as a
-- mark the page cannot fill.
local function dollarSettled(one)
    local text = tostring(one.text or '')
    if one.dollar then
        return (text:gsub('%$', function() return one.dollar end))
    end
    if one.dollarReadsSave then
        text = text:gsub('%s*Total bonus:%s*%$', '')
    end
    return text
end

-- Each bubble of one cauldron as its card's arguments, the editors' notes
-- standing in for the drawn values they name.
local function cards(wanted)
    local notes = reader()
    local out = {}
    for _, one in ipairs(T.values('Alchemy', 'values').cauldrons[wanted] or {}) do
        -- The card fills { with its bonus; the game writes some values as } or $.
        local bonus = dollarSettled(one)
        if one.dollarReadsSave then
            bonus = bonus:gsub('%$', 'X')
        elseif not bonus:find('{', 1, true) then
            bonus = bonus:gsub('[}%$]', '{', 1)
        end
        bonus = bonus:gsub('%s*@%s*', ' ')
        -- The game's font draws ] as a superscript 2 (BUG] is Bug²).
        local values = { number = figure(one.number), name = (T.name(one.name):gsub('%]', '²')), bonus = bonus,
            x1 = figure(one.x1), x2 = figure(one.x2), func = one.func or '' }
        -- The most the bonus counts for where the game reads it; a reduction it shares with its vial says so.
        if one.cap then
            values.notes = 'Counts up to ' .. figure(one.cap) .. '%' .. (one.capSharedWithVial and ', with its vial' or '')
        end
        local types, costs = {}, {}
        for at, need in ipairs(one.materials) do
            if at == 1 then
                types[#types + 1] = first(need, values)
            else
                values['material' .. at] = need.kind == 'Liquid' and LIQUIDS[tonumber(need.id)] or need.name or need.id
                types[#types + 1] = need.kind == 'Liquid' and '1' or '0'
            end
            costs[#costs + 1] = figure(need.quantity)
        end
        values.matType = table.concat(types, ',')
        values.baseCost = table.concat(costs, ',')
        -- Notes name a bubble as the game does, with ] as ² (BUG² for BUG]).
        local note = notes.get(wanted, (one.name:gsub('%]', '²'))) or {}
        -- A note naming the first material another way stands in for the drawn one.
        if (note.icon1 and note.icon1 ~= '') or (note.spice1 and note.spice1 ~= '') then
            values.material1, values.icon1 = nil, nil
        end
        local card = {}
        for _, param in ipairs(PARAMS) do
            local value = (note[param] and note[param] ~= '') and note[param] or values[param]
            if value and value ~= '' then card[param] = value end
        end
        -- The Quick Look fills the game's own text from the bubble's curve.
        card.quick = (note.bonus and note.bonus ~= '') and note.bonus or dollarSettled(one)
        card.curve = one.curve
        out[#out + 1] = card
    end
    return out
end

function p.bubbles(frame)
    local wanted = frame.args.cauldron
    local out = {}
    for _, card in ipairs(cards(wanted)) do
        local call = { '{{Bubble' }
        for _, param in ipairs(PARAMS) do
            if card[param] then call[#call + 1] = param .. '=' .. card[param] end
        end
        out[#out + 1] = table.concat(call, '\n|') .. '}}'
    end
    for _, line in ipairs(reader().problems(wanted or '')) do out[#out + 1] = line end
    local text = table.concat(out, '\n')
    if frame.args.raw == '1' then return text end
    return frame:preprocess(text)
end

-- The cauldron's colour: its CSS class (<colour>-cauldron) and its bubbles'
-- pictures (<Colour>Bubble<number>.png) are named after it.
local COLOURS = { ['Power Cauldron'] = 'Orange', ['Quicc Cauldron'] = 'Green', ['High-IQ Cauldron'] = 'Purple',
    ['Kazam Cauldron'] = 'Yellow' }

-- One row a bubble, at a glance: its picture, name, materials and bonus. The
-- game's placeholder bubbles (named Bubble) are left out.
function p.quickLook(frame)
    local wanted = frame.args.cauldron
    local colour = COLOURS[wanted] or 'Orange'
    local rows = {}
    for _, card in ipairs(cards(wanted)) do
        if card.name ~= 'Bubble' then
            -- The bonus with its marks filled from the bubble's curve: `{` the
            -- bonus, `}` one plus it in hundredths; a mark with no curve, or one
            -- the game fills from the player, is X.
            local fill = {}
            if card.curve then
                fill['{'] = PerLevel.text(card.curve)
                fill['}'] = PerLevel.text(card.curve, 'multi')
            end
            local effect = tostring(card.quick or ''):gsub('%s*@%s*', ' ')
                :gsub('[{}%$]', function(mark) return fill[mark] or 'X' end)
            local materials = {}
            if card.material1 then materials[#materials + 1] = '{{ItemDisplay|' .. card.material1 .. '}}' end
            if card.icon1 then materials[#materials + 1] = '{{Icons|' .. card.icon1 .. '|text=' .. card.icon1 .. '}}' end
            if card.spice1 then materials[#materials + 1] = '{{Spice|' .. card.spice1 .. '}}' end
            if card.material2 then materials[#materials + 1] = '{{ItemDisplay|' .. card.material2 .. '}}' end
            rows[#rows + 1] = { key = card.name, cells = {
                icon = '[[File:' .. colour .. 'Bubble' .. card.number .. '.png|48px|link=]]',
                name = card.name,
                materials = '<ul style="list-style-type:none; margin: 0 5px 0 0;"><li>' ..
                    table.concat(materials, '</li><li>') .. '</li></ul>',
                effect = effect,
            }, attrs = { icon = 'class="icon"', name = 'class="name" id="' .. card.name .. '"' } }
        end
    end
    -- The site's bubble-table look, in the cauldron's colour: it stays a table.
    return '==Quick Look==\n' .. T.draw(frame, { form = 'table', caption = frame.args.caption or 'Quick Look',
        class = 'wikitable bubble-table ' .. colour:lower() .. '-cauldron', rows = rows,
        columns = { { id = 'icon', head = 'Icon' }, { id = 'name', head = 'Name' },
            { id = 'materials', head = 'Materials' }, { id = 'effect', head = 'Description' } } })
end

-- A bubble's bonus at a level, from its curve as the game computes it: `add`
-- base + per × level, `addDecay` the same to level 50,000 and per × 50,000 plus
-- per × 50,000 × (level − 50,000) ÷ (level + 100,000) past it, `decay`
-- base + x1 × level ÷ (x2 + level), `decayMulti` one plus that.
local function valueAt(curve, level)
    local kind = curve.kind
    if kind == 'addDecay' and level > 50000 then
        local over = level - 50000
        return (curve.base or 0) + curve.per * 50000 * (1 + over / (over + 150000))
    elseif kind == 'add' or kind == 'addDecay' then
        return (curve.base or 0) + curve.per * level
    elseif kind == 'decay' then
        return (curve.base or 0) + curve.x1 * level / (curve.x2 + level)
    elseif kind == 'decayMulti' then
        return 1 + curve.x1 * level / (curve.x2 + level)
    end
    return nil
end

-- The levels a bubble's bonus is shown at, as the game's own thresholds.
local CHART_LEVELS = '25,50,100,200,500,1000,2000,5000,10000,20000,50000,100000'

-- One row a bubble: its picture, name and bonus (the game's text with its fill),
-- then the bonus at each of `levels` (a comma list; CHART_LEVELS by default). A
-- multiplier's value carries its x. The game's placeholder bubbles (named
-- Bubble) are left out.
function p.chart(frame)
    local wanted = frame.args.cauldron
    local colour = COLOURS[wanted] or 'Orange'
    local levels = {}
    for one in mw.text.gsplit(frame.args.levels or CHART_LEVELS, ',', true) do
        local level = tonumber(mw.text.trim(one))
        if level then levels[#levels + 1] = level end
    end
    local columns = { { id = 'icon', head = ' ' }, { id = 'name', head = 'Name' }, { id = 'effect', head = 'Bonus' } }
    for _, level in ipairs(levels) do
        columns[#columns + 1] = { id = 'lv' .. level, head = 'Lv ' .. mw.language.getContentLanguage():formatNum(level),
            align = 'right' }
    end
    local rows = {}
    for _, card in ipairs(cards(wanted)) do
        if card.name ~= 'Bubble' then
            local fill = {}
            if card.curve then
                fill['{'] = PerLevel.text(card.curve)
                fill['}'] = PerLevel.text(card.curve, 'multi')
            end
            local cells = {
                icon = '[[File:' .. colour .. 'Bubble' .. card.number .. '.png|48px|link=]]',
                name = card.name,
                effect = tostring(card.quick or ''):gsub('%s*@%s*', ' ')
                    :gsub('[{}%$]', function(mark) return fill[mark] or 'X' end),
            }
            for _, level in ipairs(levels) do
                local value = card.curve and valueAt(card.curve, level)
                cells['lv' .. level] = value and (T.amount(math.floor(value * 1000 + 0.5) / 1000) ..
                    (card.curve.kind == 'decayMulti' and 'x' or '')) or ''
            end
            rows[#rows + 1] = { key = card.name, cells = cells }
        end
    end
    return T.draw(frame, { name = 'chart', caption = frame.args.caption or (wanted .. ' bubbles by level'),
        class = 'wikitable', rows = rows, columns = columns })
end


return p