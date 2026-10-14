-- Draws Sneaking's tables from the data IdleonWikiBot publishes.
--
-- The data lives in the tables of Module:Sneaking/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
-- The wiki's own facts live on Data:Sneaking Notes (see Template:TableNote).
--
-- p.floors     every floor: boss, loot (with what a Sneak Mastery rank adds),
--              stealth for 0% detection, door HP, coin and EXP gain
-- p.untie      the floor each character's Ninja Twin starts on
-- p.upgrades   the Ninja Knowledge upgrades under a heading for each way they open
--              (from the start, a Sneak Mastery rank, a Pillar Coral level): picture and
--              name, what each needs, bonus, cost
-- p.emporium   the Jade Emporium, in the Emporium's order: name, text, the price of
--              its place, notes
-- p.scientist  the Emporium's Science upgrades, for Farming's Scientist Blobulyte
-- p.helmets    helmets: name, drop chance per floor, floors
-- p.weapons    nunchaku, kunai and gloves in their groups: name, base, drop, floor
-- p.charms     charms: name, bonus, drop chance, floor
-- p.gems       gemstones by the Sneak Mastery rank that adds them: drop chance, floor
-- p.pristine   pristine charms, two to a row: name, bonus
-- p.symbols    symbols: name, the multiplier each puts on a slot's base chance

local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = T.subject('Sneaking', {})
local notes

local function reader()
    notes = notes or T.notes('Data:Sneaking Notes')
    return notes
end

local function whole(value)
    return string.format('%.0f', value)
end

local ROMAN = { 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X' }

-- The Sneak Mastery ranks the floors table shows figures for. The wiki's span:
-- the game sets no highest rank.
local RANKS = 8

-- Every floor's figure `key` at `rank`, as the game computes it: floor i becomes
-- factor * value * list[base] ^ rank, in floor order and in place (so floors after
-- the base one are raised to its rescaled value); then the first floor is set to
-- `first`, where the rule has one.
local function rescaled(key, rank)
    local rule = T.values('Sneaking', 'values').scaling[key]
    local out = {}
    for at, one in ipairs(T.rows('Sneaking', 'floors')) do out[at] = one[key] end
    if not rule then return out end
    local base = rule.base + 1
    for at = 1, #out do
        out[at] = rule.factor * out[at] * out[base] ^ rank
    end
    if rule.first then out[1] = rule.first end
    return out
end

-- A floor's figure: its base value, then its value at each rank where a rank
-- changes it. `scale` turns the list's value into the figure shown.
local function figure(key, at, scale)
    local base = scale(T.rows('Sneaking', 'floors')[at][key])
    local lines, changed = {}, false
    for rank = 1, RANKS do
        local value = scale(rescaled(key, rank)[at])
        if value ~= base then changed = true end
        lines[#lines + 1] = "'''" .. ROMAN[rank] .. ":''' " .. T.amount(value)
    end
    if not changed then return T.amount(base) end
    return "'''Base:''' " .. T.amount(base) .. "<br>'''Mastery Rank:'''<br>" .. table.concat(lines, '<br>')
end

local function same(value) return value end
-- The game's DetectionDEC is 1 - 1.1 S / (S + D): a stealth S of ten times the
-- floor's D reaches 0%.
local function stealth(value) return 10 * value end

-- The Sneak Mastery rank that adds a drop, as the wiki marks it.
local function mastery(rank)
    return "{{Tooltip|Sneak Mastery|'''(MR " .. (ROMAN[rank] or whole(rank)) .. ")'''}}"
end

-- A drop that needs a character of one class on the account.
local function needs(className)
    return '<br>Needs a [[' .. className .. ']] on the account'
end

-- An item's chance on each floor that drops it, and the floors. `ranked` marks
-- a drop a Sneak Mastery rank adds; a table grouped by rank leaves it out.
local function drops(list, ranked)
    local count = 0
    for _ in ipairs(list) do count = count + 1 end
    if count == 0 then return '', '' end
    local function place(one)
        return (ranked and one.rank and (' ' .. mastery(one.rank)) or '') ..
            (one.className and needs(one.className) or '')
    end
    if count == 1 then
        return T.chance(list[1].chance), 'Floor #' .. whole(list[1].floor) .. place(list[1])
    end
    local chances, floors = {}, {}
    for _, one in ipairs(list) do
        chances[#chances + 1] = 'Floor #' .. whole(one.floor) .. ': ' .. T.chance(one.chance)
        floors[#floors + 1] = '#' .. whole(one.floor) .. place(one)
    end
    return table.concat(chances, '<br>'), 'Floors ' .. table.concat(floors, ', ')
end

local PREFIX = { charm = 'Charm ', gemstone = 'Gem ', pristineCharm = 'Charm ' }

local function icon(name, prefix)
    return '{{Icons|' .. (prefix or '') .. name .. '|text=' .. name .. '}}'
end

function p.floors(frame)
    local rows = { { raw = "|-class='headerRow-0'\n!#!!Boss!!Loot Table!!Stealth for 0% Detection!!Door HP!!Coin Gain!!Exp Gain" } }
    for at, one in ipairs(T.rows('Sneaking', 'floors')) do
        local loot = {}
        for _, item in ipairs(one.loot) do
            loot[#loot + 1] = '*' .. icon(item.name, PREFIX[item.kind])
        end
        for _, item in ipairs(one.mastery) do
            loot[#loot + 1] = '*' .. icon(item.name, PREFIX[item.kind]) .. ' ' .. mastery(item.rank) ..
                (item.className and (' (needs a [[' .. item.className .. ']])') or '')
        end
        local floor = whole(one.floor)
        rows[#rows + 1] = { key = floor, cells = {
            floor = floor,
            -- The first floor is the Dojo Ghost's, and has no boss.
            boss = one.floor == 1 and 'Safe Room' or ('[[File:Sneaking_Boss_' .. whole(one.floor - 1) .. '.png|link=]]'),
            loot = '\n' .. table.concat(loot, '\n'),
            stealth = figure('detection', at, stealth),
            door = figure('doorHp', at, same), coins = figure('coins', at, same), exp = figure('exp', at, same),
        } }
    end
    return T.draw(frame, { name = 'floors', notes = reader(), class = 'wikitable stickyHeader mw-collapsible mw-collapsed',
        head = false, columns = { { id = 'floor' }, { id = 'boss' }, { id = 'loot' }, { id = 'stealth' },
            { id = 'door' }, { id = 'coins' }, { id = 'exp' } }, rows = rows })
end

function p.untie(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Sneaking', 'twins')) do
        -- The first character starts untied on the first floor.
        if one.slot > 0 then
            local character = whole(one.slot + 1)
            rows[#rows + 1] = { key = character, cells = { character = character, floor = whole(one.startFloor + 1) } }
        end
    end
    return T.draw(frame, { name = 'untie', notes = reader(),
        columns = { { id = 'character', head = 'Character ' }, { id = 'floor', head = 'Floor' } }, rows = rows })
end

-- Where the game's upgrades stand in the order a player can buy them: the ones
-- open from the start first (an upgrade after the one it needs), then those a
-- Sneak Mastery rank opens, then those a Pillar Coral level opens.
local function opening(one)
    if one.coralLevel then return 3, 0 end
    if one.masteryRank then return 2, one.masteryRank end
    return 1, 0
end

-- How far down its chain of prerequisites an upgrade stands.
local function depths(list)
    local byName, out = {}, {}
    for _, one in ipairs(list) do byName[one.name] = one end
    local function depth(one)
        if out[one.name] == nil then
            local before = one.needs and byName[one.needs]
            out[one.name] = before and (depth(before) + 1) or 0
        end
        return out[one.name]
    end
    for _, one in ipairs(list) do depth(one) end
    return out
end

local function requirement(one)
    if one.coralLevel then
        return '[[Coral Reef|Pillar Coral]] Level ' .. whole(one.coralLevel)
    end
    return one.needs and ('Needs ' .. one.needs) or 'Open from the start'
end

local function heading(group, step)
    if group == 3 then return 'Pillar Coral Levels' end
    if group == 2 then return 'Sneak Mastery Rank ' .. whole(step) end
    return 'Open from the Start'
end

function p.upgrades(frame)
    local list = {}
    for _, one in ipairs(T.rows('Sneaking', 'upgrades')) do list[#list + 1] = one end
    local deep = depths(list)
    table.sort(list, function(a, b)
        local groupA, stepA = opening(a)
        local groupB, stepB = opening(b)
        if groupA ~= groupB then return groupA < groupB end
        if stepA ~= stepB then return stepA < stepB end
        if deep[a.name] ~= deep[b.name] then return deep[a.name] < deep[b.name] end
        return a.position < b.position
    end)
    local out, rows, at = {}, {}, nil
    local function flush()
        if #rows == 0 then return end
        out[#out + 1] = '===' .. heading(at.group, at.step) .. '===\n' ..
            T.draw(frame, { name = 'upgrades', notes = reader(), form = 'upgrade', caption = '&#32;',
                columns = { { id = 'name', head = 'Upgrade' }, { id = 'picture', head = 'Picture', role = 'image' },
                    { id = 'requires', head = 'Requires' },
                    { id = 'bonus', head = 'Bonus' }, { id = 'cost', head = '{{Icons|Jade Coin|24px}} Cost' } },
                rows = rows })
        rows = {}
    end
    for _, one in ipairs(list) do
        local group, step = opening(one)
        if at and (at.group ~= group or at.step ~= step) then flush() end
        at = { group = group, step = step }
        rows[#rows + 1] = { key = one.name, cells = {
            name = one.name,
            picture = '[[File:' .. one.name .. '.png|link=]]',
            requires = requirement(one),
            -- { is the bonus, } the bonus as a multiplier.
            bonus = T.text(one.text, { ['{'] = T.perLevel(one.perLevel),
                ['}'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')' }),
            -- Typed a level, the jade it costs: the bot's formula, before discounts.
            cost = (function(today)
                if not one.costFormula then return today end
                return T.costs({ formula = one.costFormula, unit = 'x Jade Coin', today = today,
                    note = 'Before discounts.' })
            end)("'''Base Cost:''' " .. T.amount(one.costBase) .. "<br>'''Increment:''' " ..
                string.format('%.10g', one.costExponent) .. 'x'),
        } }
    end
    flush()
    return table.concat(out, '\n')
end

-- What an upgrade unlocks elsewhere, one line each: a lab bonus, an island's
-- artifacts, the Jewel Spinner's jewels, an MSA bonus.
local function unlocks(one)
    local lines = {}
    if one.labBonus then lines[#lines + 1] = 'Adds the [[Laboratory]] bonus ' .. one.labBonus end
    if one.island then
        local names = {}
        for _, name in ipairs(one.artifacts or {}) do names[#names + 1] = name end
        lines[#lines + 1] = one.island .. ' holds ' .. #names .. ' artifacts: ' .. mw.text.listToText(names)
    end
    if one.jewels then
        local names = {}
        for _, name in ipairs(one.jewels) do names[#names + 1] = name end
        lines[#lines + 1] = 'Adds to the Jewel Spinner: ' .. mw.text.listToText(names)
    end
    if one.msaPerTenWaves then
        lines[#lines + 1] = 'The MSA bonus: +' .. string.format('%.10g', one.msaPerTenWaves) .. '% per 10 total waves'
            .. (one.msaWavesFrom and (' past ' .. one.msaWavesFrom) or '')
    end
    if #lines == 0 then return '' end
    return "<br><small>''" .. table.concat(lines, "''<br>''") .. "''</small>"
end

function p.emporium(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Sneaking', 'emporium')) do
        rows[#rows + 1] = {
            key = one.name,
            attrs = { bonus = 'id="' .. mw.uri.anchorEncode(one.name) .. '" style="text-align:center;"' },
            cells = {
                bonus = '[[File:Emporium ' .. one.name .. '.png|link=]]<br><b>' .. one.name .. '</b>',
                description = T.text(one.text) .. unlocks(one), price = one.price and T.amount(one.price) or '',
                note = '',
            },
        }
    end
    return T.draw(frame, { name = 'emporium', notes = reader(), class = 'wikitable mw-collapsible mw-collapsed',
        columns = { { id = 'bonus', head = 'Bonus' }, { id = 'description', head = 'Description' },
            { id = 'price', head = 'Price' }, { id = 'note', head = 'Notes' } }, rows = rows })
end

function p.scientist(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Sneaking', 'emporium')) do
        if one.name:find('Science', 1, true) then
            rows[#rows + 1] = { key = one.name, cells = {
                image = '[[File:Emporium ' .. one.name .. '.png|link=]]', name = one.name, bonus = T.text(one.text),
            } }
        end
    end
    return T.draw(frame, { name = 'scientist', notes = reader(),
        columns = { { id = 'image', head = 'Image ' }, { id = 'name', head = 'Name ' }, { id = 'bonus', head = ' Bonus' } },
        rows = rows })
end

function p.helmets(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Sneaking', 'hats')) do
        local chance, source = drops(one.drops)
        rows[#rows + 1] = { key = one.name, cells = { name = icon(one.name), drop = chance, source = source } }
    end
    return T.draw(frame, { name = 'helmets', notes = reader(), class = 'wikitable sortable mw-collapsible',
        columns = { { id = 'name', head = 'Name' }, { id = 'drop', head = 'Drop Rate' }, { id = 'source', head = 'Source' } },
        rows = rows })
end

-- The game's hand item kinds, in the order the wiki lists them, with the wiki's
-- titles: 1 the nunchaku, 2 the kunai, 0 the gloves.
local GROUPS = {
    { kind = 1, title = 'Nunchaku', base = 'Base Dmg' },
    { kind = 2, title = 'Kunai', base = 'Base Rate' },
    { kind = 0, title = 'Gloves', base = 'Base Rate' },
}

function p.weapons(frame)
    local rows = {}
    for _, group in ipairs(GROUPS) do
        rows[#rows + 1] = { raw = "!style='text-align: center' colspan='4'|" .. group.title ..
            '\n|-\n!Item!!' .. group.base .. '!!Drop Rate!!Source' }
        for _, one in ipairs(T.rows('Sneaking', 'hands')) do
            if one.hand == group.kind then
                local chance, source = drops(one.drops)
                rows[#rows + 1] = { key = one.name, cells = {
                    item = icon(one.name), base = T.amount(one.base), drop = chance, source = source,
                } }
            end
        end
    end
    return T.draw(frame, { name = 'weapons', notes = reader(), class = 'wikitable mw-collapsible', head = false,
        columns = { { id = 'item' }, { id = 'base' }, { id = 'drop' }, { id = 'source' } }, rows = rows })
end

-- A charm's bonus from level 0 to its limit (the game's ItemStat).
local function charmRange(one)
    if not one.low then return nil end
    return '{' .. string.format('%.10g', one.low) .. ' to ' .. string.format('%.10g', one.high) .. ' by level}'
end

function p.charms(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Sneaking', 'charms')) do
        local chance, source = drops(one.drops, true)
        -- The charm's stat by its level (its curve, which the row's box computes),
        -- or, without one, from level 0 to its limit.
        local fill
        if one.curve then
            fill = { ['{'] = PerLevel.text(one.curve), ['}'] = PerLevel.text(one.curve, 'multi') }
        else
            local range = charmRange(one)
            fill = { ['{'] = range, ['}'] = range and ('(1 + ' .. range .. ' ÷ 100)') }
        end
        rows[#rows + 1] = { key = one.name, cells = {
            item = icon(one.name, 'Charm '),
            description = T.text(one.text, fill),
            drop = chance, source = source,
        } }
    end
    return T.draw(frame, { name = 'charms', notes = reader(), class = 'wikitable mw-collapsible',
        columns = { { id = 'item', head = 'Item' }, { id = 'description', head = 'Description' },
            { id = 'drop', head = 'Drop Rate' }, { id = 'source', head = 'Source' } }, rows = rows })
end

-- A gemstone's label as its collection draws it: { is +, } the bonus by gems
-- collected (its curve, which the row's box computes), $ that bonus as a
-- discount. Without a curve, } is the bonus from the first gem to its limit.
local function gem(one)
    if not one.text then return '' end
    local bonus, multi
    if one.curve then
        bonus, multi = PerLevel.text(one.curve), PerLevel.text(one.curve, 'multi')
    else
        local low, high = string.format('%.10g', one.base), string.format('%.10g', one.base + one.scale)
        bonus = '{' .. low .. ' to ' .. high .. ' by gems collected}'
        multi = '(1 + ' .. bonus .. ' ÷ 100)'
    end
    -- The game breaks the line (@) to fit its tooltip; the table's cell wraps
    -- on its own, so a break is a space here.
    return T.text((one.text:gsub('%s*@%s*', ' ')), { ['{'] = '+', ['}'] = bonus,
        ['$'] = '100 × (1 − 1 ÷ ' .. multi .. ')' })
end

function p.gems(frame)
    local rows, ranks = {}, {}
    for _, one in ipairs(T.rows('Sneaking', 'gems')) do
        local rank = one.drops[1] and one.drops[1].rank or 0
        ranks[rank] = ranks[rank] or {}
        table.insert(ranks[rank], one)
    end
    local order = {}
    for rank in pairs(ranks) do order[#order + 1] = rank end
    table.sort(order)
    rows[1] = { raw = '!Item!!{{Tooltip|Values before multipliers are applied|Description}}!!Drop Rate!!Source' }
    for _, rank in ipairs(order) do
        rows[#rows + 1] = { raw = "!colspan='100%'|Unlock [[#Sneak Mastery|Sneak Mastery]] from [[The Rift]] and reach Rank " ..
            (ROMAN[rank] or whole(rank)) .. ' to unlock these gems' }
        table.sort(ranks[rank], function(a, b) return a.drops[1].floor < b.drops[1].floor end)
        for _, one in ipairs(ranks[rank]) do
            local chance, source = drops(one.drops, false)
            rows[#rows + 1] = { key = one.name, cells = {
                item = icon(one.name, 'Gem '), description = gem(one), drop = chance, source = source,
            } }
        end
    end
    return T.draw(frame, { name = 'gems', notes = reader(), class = 'wikitable mw-collapsible', head = false,
        columns = { { id = 'item' }, { id = 'description' }, { id = 'drop' }, { id = 'source' } }, rows = rows })
end

-- A pristine charm's bonus as its collection screen writes it: } the value as a
-- multiplier (1 + value / 100), { the value, # nothing.
local function pristine(one)
    return T.text(one.text, {
        ['}'] = string.format('%.10g', 1 + one.value / 100),
        ['{'] = string.format('%.10g', one.value),
        ['#'] = '',
    })
end

function p.pristine(frame)
    local rows = { { raw = '!Pristine Charm!!Bonus!!Pristine Charm!!Bonus' } }
    for _, one in ipairs(T.rows('Sneaking', 'pristine')) do
        rows[#rows + 1] = { key = one.name, cells = { charm = icon(one.name, 'Charm '), bonus = pristine(one) } }
    end
    return T.draw(frame, { name = 'pristine', notes = reader(), class = 'wikitable mw-collapsible', head = false,
        perRow = 2, columns = { { id = 'charm' }, { id = 'bonus' } }, rows = rows })
end

function p.symbols(frame)
    local rows = {}
    for _, one in ipairs(T.rows('Sneaking', 'symbols')) do
        rows[#rows + 1] = { key = one.name, cells = {
            item = icon(one.name), bonus = string.format('%.10g', one.chance) .. 'x Base Chance',
        } }
    end
    return T.draw(frame, { name = 'symbols', notes = reader(),
        columns = { { id = 'item', head = 'Item' }, { id = 'bonus', head = 'Bonus' } }, rows = rows })
end

return p