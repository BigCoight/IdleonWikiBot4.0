-- Draws Farming's seeds, land ranks and stickers from the data IdleonWikiBot
-- publishes.
--
-- The data lives at Module:Farming/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Farming Notes (see Template:TableNote).
--
-- p.seeds      every seed: name, base chance to evolve, crops it grows, notes
-- p.landRanks  every land rank upgrade: picture, rank, name, value, bonus
-- p.stickers   every sticker: picture, name, seed, bonus; then the
--              event-shop stickers the depot shows and counts in no total
-- p.crops      every crop, a tab per seed: picture and name, chance to
--              evolve, growing time, EXP
-- p.market     one market's upgrades (market=day or night), four to a row
-- p.marketCalc one market's upgrades as Template:FarmUpg calculators
-- p.exotic     the Exotic Market: picture, name, a level box and the bonus at
--              that level, and when it is next on sale (Module:ExoticMarket)

local data = mw.loadJsonData('Module:Farming/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Farming Notes')
    return notes
end

function p.seeds(frame)
    local rows = {}
    for _, one in ipairs(data.seeds) do
        local name = T.name(one.name) .. ' Seed'
        rows[#rows + 1] = { key = name, cells = {
            name = '[[File:Farm_Seed_' .. T.name(one.name) .. '.gif|link=]]<br>' .. name,
            evolve = T.chance(one.evolve), crops = T.amount(one.crops),
            -- The Farming level the seed needs, the game's own (a skill starts at
            -- level 1, so 1 is met from the start); notes add to it.
            note = (one.level or 0) > 1 and ('Requires Farming Lv. ' .. T.amount(one.level)) or 'Initially unlocked',
        } }
    end
    return T.draw(frame, { name = 'seeds', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'name', head = 'Name' }, { id = 'evolve', head = 'Base Evolution Chance' },
            { id = 'crops', head = 'Available Crops Amount' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

local function figure(value)
    return string.format('%.10g', value)
end

-- A land rank upgrade's bonus: its value per level, or a curve reaching
-- curveMost times its value.
local function rankBonus(one)
    if not one.curveMost then return T.perLevel(one.value) end
    return '{' .. figure(one.curveMost * one.value) .. ' × level ÷ (' .. figure(one.curveHalf) .. ' + level)}'
end

function p.landRanks(frame)
    local rows = {}
    for _, one in ipairs(data.landRanks) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Land Rank Icon Rank ' .. string.format('%.0f', one.rank) .. '.png|link=]]',
            rank = T.amount(one.rank), name = one.name, value = T.amount(one.value),
            -- { is the upgrade's bonus at its level (the game's LankRankUpgBonus),
            -- which the text then applies per rank of the plot.
            bonus = T.text(one.text, { ['{'] = rankBonus(one) }),
        } }
    end
    return T.draw(frame, { name = 'landRanks', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Image ' }, { id = 'rank', head = ' Land Rank ' },
            { id = 'name', head = ' Name ' }, { id = 'value', head = ' Value ' }, { id = 'bonus', head = ' Bonus' } },
        rows = rows })
end

function p.stickers(frame)
    local rows = {}
    for _, one in ipairs(data.stickers) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:' .. one.image .. '|40px|link=]]',
            -- { is the bonus per sticker owned, } that as a multiplier (the game's StickerBonus).
            name = one.name, seed = T.name(one.seed), bonus = T.text(one.text, {
                ['{'] = '{' .. figure(one.perSticker) .. ' per sticker}',
                ['}'] = '(1 + {' .. figure(one.perSticker / 100) .. ' per sticker})' }),
        } }
    end
    -- The event-shop upgrades the Sticker Depot draws after the farmed stickers.
    -- The game counts them in no sticker total.
    for _, one in ipairs(data.eventStickers or {}) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:' .. one.image .. '|40px|link=]]',
            name = one.name, seed = '[[Event Shop]]',
            bonus = T.text(one.text) .. '<br><small>Not counted in Total Stickers</small>',
        } }
    end
    return T.draw(frame, { name = 'stickers', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Image ' }, { id = 'name', head = ' Sticker ' },
            { id = 'seed', head = ' Seed Type ' }, { id = 'bonus', head = ' Bonus' } }, rows = rows })
end

-- A growing time as the game writes one: 1D 2H 3M 4S, an empty part left out.
local function duration(seconds)
    local out, left = {}, math.floor(seconds)
    for _, part in ipairs({ { 86400, 'D' }, { 3600, 'H' }, { 60, 'M' }, { 1, 'S' } }) do
        local count = math.floor(left / part[1])
        left = left - count * part[1]
        if count > 0 then out[#out + 1] = count .. part[2] end
    end
    return table.concat(out, ' ')
end

-- Every crop, one tab per seed. The game names no crop: a crop is its picture
-- and its place in its seed (Basic 1), and the wiki's name for it is a note,
-- {{TableNote|crops|<crop id>|crop=Apple}}. Evolution chance, time and EXP are
-- the game's, before bonuses; a seed's last crop does not evolve.
function p.crops(frame)
    local notes = reader()
    local order, by = {}, {}
    for _, one in ipairs(data.crops) do
        if not by[one.seed] then
            by[one.seed] = {}
            order[#order + 1] = one.seed
        end
        local note = notes.get('crops', one.id)
        local name = (note and note.crop and note.crop ~= '') and note.crop
            or (T.name(one.seed) .. ' ' .. tostring(one.place + 1))
        local list = by[one.seed]
        list[#list + 1] = { key = tostring(one.id), cells = {
            name = '[[File:FarmCrop' .. tostring(one.id) .. '.png|40px|link=]] ' .. name,
            evolve = T.chance(one.evolve), time = duration(one.seconds), exp = T.amount(one.exp),
        } }
    end
    local tabs = {}
    for _, seed in ipairs(order) do
        tabs[#tabs + 1] = T.name(seed) .. '=' .. T.draw(frame, { name = 'crops', notes = notes,
            columns = { { id = 'name', head = 'Name' }, { id = 'evolve', head = 'Evo-Chance' },
                { id = 'time', head = 'Time to collect' }, { id = 'exp', head = 'Base Exp' } },
            rows = by[seed] })
    end
    return frame:extensionTag('tabber', table.concat(tabs, '\n|-|\n'))
end

-- The Day Market is the game's first eight upgrades, the Night Market the rest.
local DAY_MARKET = 8

local function inMarket(market, at)
    if market == 'night' then return at > DAY_MARKET end
    return at <= DAY_MARKET
end

local function figure(value)
    return string.format('%.10g', value)
end

-- An upgrade's text with its per-level amount: { is the amount, } a multiplier
-- of 1 plus the amount in hundredths (the game writes the x after it).
local function marketText(one)
    local curve = { kind = 'add', per = one.perLevel }
    return T.text(one.text, {
        ['{'] = "'''" .. PerLevel.text(curve) .. "'''",
        ['}'] = "'''" .. PerLevel.text(curve, 'multi') .. "'''",
        -- The game writes ~ as itself here ("crop value ~ EXP").
        ['~'] = '~',
    })
end

-- One market's upgrades (market=day or night), four to a row, as the market
-- draws them: name, text, highest level, cost and its growth, the crop it is
-- paid in and how often that crop moves on, and the crops found that open it.
function p.market(frame)
    local market = frame.args.market or 'day'
    local rows = {}
    for at, one in ipairs(data.markets) do
        if inMarket(market, at) then
            local lines = { "'''" .. T.name(one.name) .. "'''", "''" .. marketText(one) .. "''",
                "'''Max Lvl:''' " .. T.amount(one.maxLevel) }
            local cost = "'''Base Cost:''' " .. T.amount(one.cost)
            if market == 'day' then cost = cost .. ' {{Icons|FarmCrop' .. string.format('%d', one.cropId) .. '|20}}' end
            lines[#lines + 1] = cost
            if one.maxLevel > 1 then lines[#lines + 1] = "'''Increment:''' " .. figure(one.costExponent) .. 'x/Lvl' end
            if market == 'day' then
                lines[#lines + 1] = 'Next Crop To Upgrade Every ' .. string.format('%d', math.ceil(1 / one.cropIdIncrement - 1e-9)) .. ' Lvl'
            end
            lines[#lines + 1] = one.cropsFound > 0 and ("'''Find " .. string.format('%d', one.cropsFound) .. " Crops in Total to Unlock'''")
                or "'''Initially unlocked'''"
            rows[#rows + 1] = { key = one.name, cells = { card = table.concat(lines, '<br>') } }
        end
    end
    return T.draw(frame, { name = 'market', notes = reader(), form = 'table', style = 'text-align:center', perRow = 4, head = false,
        rows = { { raw = "!colspan='4' style='text-align:center'|Name & Description" }, unpack(rows) },
        columns = { { id = 'card' } } })
end

-- One market's upgrades as Template:FarmUpg calculators (market=day or night),
-- four to a row: the template works out each level's cost and bonus.
function p.marketCalc(frame)
    local market = frame.args.market or 'day'
    local rows = {}
    for at, one in ipairs(data.markets) do
        if inMarket(market, at) then
            local kind = market == 'night' and 'Night' or (at == 1 and 'First' or 'Normal')
            -- The calculator fills every { with its own result; } is the bonus as
            -- a multiplier, written with its braces escaped so the calculator
            -- leaves it alone.
            local multi = PerLevel.plain({ kind = 'add', per = one.perLevel }, 'multi')
                :gsub('{', '&#123;'):gsub('}', '&#125;')
            local text = tostring(one.text):gsub('}', function() return multi end)
            local args = { name = one.name, textArr = text, cropId = figure(one.cropId),
                cropIdIncrement = figure(one.cropIdIncrement), cost = figure(one.cost), costExponent = figure(one.costExponent),
                bonusPerLvl = figure(one.perLevel), max = figure(one.maxLevel), marketType = kind }
            rows[#rows + 1] = { key = one.name, cells = { card = frame:expandTemplate { title = 'FarmUpg', args = args } } }
        end
    end
    local title = market == 'night' and 'Night Market' or 'Day Market'
    return T.draw(frame, { name = 'marketCalc', form = 'table', class = 'wikitable wikitablecellborders', perRow = 4, head = false,
        rows = { { raw = "!colspan='4'|" .. title }, unpack(rows) }, columns = { { id = 'card' } } })
end

-- An Exotic upgrade's bonus over a level, from its curve, in the gadget's
-- formula language: per x level (add), or x1 x level / (x2 + level) (decay).
-- `scale` divides the bonus (100 for the game's } multiplier); `level` is the
-- formula's level field.
local function exoticCurve(curve, scale, level)
    if curve.kind == 'decay' then
        return figure(curve.x1 / scale) .. ' * ' .. level .. ' / (' .. figure(curve.x2) .. ' + ' .. level .. ')'
    end
    return figure(curve.per / scale) .. ' * ' .. level
end

-- The bonus cell: the game's text with { as the bonus and } as 1 + the bonus in
-- hundredths, each rounded to two places as the market draws them, and $ as
-- the bonus rounded up. Before a level is typed each reads as its curve, in
-- Module:PerLevel's bare notation (the field is this row's own calculator, so no
-- level-box span); the game's text carries the x after }. The closing brace is
-- &#125; so the template call does not take it.
local function exoticText(one, level)
    local function field(formula, notation)
        return "'''{{Calculator|type=plain|formula=" .. formula .. '|default=' ..
            notation:gsub('}$', '&#125;') .. "}}'''"
    end
    local curve = one.curve
    return T.text(one.text, {
        ['{'] = field('round(' .. exoticCurve(curve, 1, level) .. ', 2)', PerLevel.plain(curve, 'value')),
        ['}'] = field('round(1 + ' .. exoticCurve(curve, 100, level) .. ', 2)', PerLevel.plain(curve, 'multi')),
        ['$'] = field('ceil(' .. exoticCurve(curve, 1, level) .. ')', PerLevel.plain(curve, 'up')),
    })
end

-- The Exotic Market, in the game's order. Each row's level box is lvl<index>,
-- the game's row number; the row's anchor is its name.
function p.exotic(frame)
    local when = require('Module:ExoticMarket')._when
    local rows = {}
    for _, one in ipairs(data.exotic) do
        local level = 'lvl' .. string.format('%d', one.index)
        rows[#rows + 1] = { key = one.name, attrs = { image = 'id="' .. one.name .. '"' }, cells = {
            image = '[[File:FarmCrop' .. string.format('%d', one.cropId) .. '.png|link=]]',
            name = "'''" .. T.name(one.name) .. "'''",
            effect = '{{Calculator|id=' .. level .. '|placeholder=Level|size=5|min=0}}<br>' .. exoticText(one, level),
            next = when({ one.name }),
        } }
    end
    -- A table, not cards: it sorts by Next Available, this week's first.
    return T.draw(frame, { name = 'exotic', notes = reader(), caption = frame.args.caption or 'Exotic Market',
        form = 'table',
        class = 'wikitable wikitable-sortable mw-collapsible',
        attrs = "data-sortable-options='Next Available=Currently Available' data-sortable-default='Next Available=Currently Available'",
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'effect', head = 'Effect' }, { id = 'next', head = 'Next Available' } },
        rows = rows })
end

return p
