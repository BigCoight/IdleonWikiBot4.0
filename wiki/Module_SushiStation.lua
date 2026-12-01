-- Reads the Sushi Station data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives in the tables of Module:SushiStation/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.
--
-- p.store     emits one SushiStore per sushi and one SushiUpgradeStore per
--             station upgrade. Data:Sushi Station calls this, and that is
--             what fills the Sushi and SushiUpgrades Cargo tables.
-- p.sushi     draws every sushi by tier, from the data.
-- p.upgrades  draws the station's upgrades in the order the game lists them,
--             from the data.
--
-- The tables read the data directly and fill each mark through
-- Module:PerLevel from the curve the bot publishes; the Cargo tables stay for
-- whatever queries them.

local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')
local p = T.subject('SushiStation', {})

local value = T.asText

function p.store(frame)
    -- `expandTemplate` passes each value as it is, and one call per row keeps
    -- the store out of the post-expand limit.
    local out = {}
    for _, one in ipairs(T.rows('SushiStation', 'sushi')) do
        out[#out + 1] = frame:expandTemplate {
            title = 'SushiStore',
            args = {
                tier = value(one.tier),
                name = value(one.name),
                nameKey = value(one.nameKey),
                unlockBonus = value(one.unlockBonus),
                bonus = value(one.bonus),
                knowledgeCategory = value(one.knowledgeCategory),
                knowledge = value(one.knowledge),
                knowledgeBase = value(one.knowledgeBase),
            },
        }
    end
    for _, one in ipairs(T.rows('SushiStation', 'upgrades')) do
        out[#out + 1] = frame:expandTemplate {
            title = 'SushiUpgradeStore',
            args = {
                order = value(one.order),
                row = value(one.row),
                name = value(one.name),
                nameKey = value(one.nameKey),
                description = value(one.description),
                researchLevel = value(one.researchLevel),
                bonusPerLevel = value(one.bonusPerLevel),
                maxLevel = value(one.maxLevel),
                costExponent = value(one.costExponent),
                costMultiplier = value(one.costMultiplier),
                firstCost = value(one.firstCost),
                costToMax = value(one.costToMax),
            },
        }
    end
    return table.concat(out, '\n')
end

-- The game's text as a page shows it. `@` is the game's line break: a run of
-- them is one break, and one at either end is dropped. A mark in `fill` is
-- written as given; every other mark stands for a number the game fills from
-- a save, and is shown as X.
local function said(text, fill)
    fill = fill or {}
    local out = tostring(text or '')
    out = (out:gsub('%s*@[%s@]*', '@'))
    out = (out:gsub('^@', ''))
    out = (out:gsub('@$', ''))
    out = (out:gsub('@', '<br>'))
    out = (out:gsub('[{}%$%^~]', function(mark) return fill[mark] or 'X' end))
    return T.glyphs(out, 'Sushi Station')
end

-- The game's text without the lines that only report the station's own state
-- at `$` ("Your current rate is $", a line that is nothing but `$`): the wiki
-- has no save to fill them from. A `$` inside a sentence that states the bonus
-- stays, and is shown as X.
local function withoutReadouts(text)
    local kept = {}
    for line in mw.text.gsplit(tostring(text or ''), '@', true) do
        local trimmed = mw.text.trim(line)
        if not (trimmed == '$' or trimmed:find('^Your current .*%$$')) then kept[#kept + 1] = line end
    end
    return table.concat(kept, '@')
end

-- The marks a curve fills: `{` its value, `}` one plus it in hundredths. The
-- Bonus screen also writes the value at `^`, in its small notation.
local function marks(curve, small)
    if not curve then return {} end
    local fill = { ['{'] = PerLevel.text(curve), ['}'] = PerLevel.text(curve, 'multi') }
    if small then fill['^'] = fill['{'] end
    return fill
end

-- Every amount is drawn as {{Numdisplay}} draws it: the game's own notation,
-- the exact figure on hover. Called directly rather than through the template.
local Numbers = require('Module:NumberFormater')

local function amount(text)
    if text == nil or tostring(text) == '' then return '&mdash;' end
    return Numbers.formatnumberwithtootip(tostring(text))
end

local function named(row)
    return row.name ~= nil and tostring(row.name) ~= ''
end

-- Every sushi, by tier. A knowledge bonus is per knowledge level; a perfected
-- sushi gives a multiple of it, said once under the table where every sushi
-- shares it.
function p.sushi(frame)
    local drawn, times = {}, {}
    for _, one in ipairs(T.rows('SushiStation', 'sushi')) do
        if named(one) then
            drawn[#drawn + 1] = { key = tostring(one.name), cells = {
                tier = tostring(one.tier),
                image = '[[File:Sushi Station Sushi ' .. tostring(one.tier) .. '.png|link=]]',
                name = "'''" .. tostring(one.name) .. "'''",
                bonus = said(one.unlockBonus), knowledge = said(one.knowledge, marks(one.knowledgeCurve, true)),
            } }
            if one.perfectedTimes then times[tostring(one.perfectedTimes)] = true end
        end
    end
    local out = T.draw(frame, { name = 'sushi', rows = drawn, columns = {
        { id = 'tier', head = 'Tier' }, { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
        { id = 'bonus', head = 'Bonus' }, { id = 'knowledge', head = 'Knowledge Bonus' } } })
    local shared = next(times)
    if shared and next(times, shared) == nil then
        out = out .. "\n''A Knowledge Bonus is per knowledge level, and " .. shared ..
            "× that once the sushi is perfected.''"
    end
    return out
end

-- A generated note under a cell: what the game shows in place of a number, or its doubling.
local function generatedNote(note)
    if not note or note == '' then return '' end
    return "<br><small>''" .. note .. "''</small>"
end

-- The station's upgrades, in the order the game lists them.
function p.upgrades(frame)
    local drawn = {}
    for _, one in ipairs(T.rows('SushiStation', 'upgrades')) do
        if named(one) then
            -- `$` is a curve of the upgrade's level, a constant (the station's
            -- multipliers on it read a save), or the station's own state.
            local fill, text = marks(one.curve), one.description
            if one.dollarCurve then
                fill['$'] = PerLevel.text(one.dollarCurve)
            elseif one.dollarValue then
                fill['$'] = T.figure(one.dollarValue)
            elseif one.dollarReadsSave then
                text = withoutReadouts(text)
            end
            -- Typed a level, its costs from the bot's formula, before discounts.
            local first = amount(one.firstCost)
            if one.costFormula and one.maxLevel ~= 1 then
                first = T.costs({ formula = one.costFormula, max = one.costToMax and one.maxLevel, today = first,
                    note = 'Before discounts.' })
            end
            drawn[#drawn + 1] = { key = tostring(one.name), maxLevel = one.costToMax and one.maxLevel, cells = {
                image = '[[File:SushiUpg' .. tostring(one.row) .. '.png|link=]]',
                research = amount(one.researchLevel), name = "'''" .. tostring(one.name) .. "'''",
                bonus = said(text, fill) .. generatedNote(one.dollarNote) .. generatedNote(one.capNote), perLevel = amount(one.bonusPerLevel), max = amount(one.maxLevel),
                first = first, mult = amount(one.costExponent), toMax = amount(one.costToMax),
            } }
        end
    end
    return T.draw(frame, { name = 'upgrades', rows = drawn, columns = {
        { id = 'image', head = 'Image', card = 'head' },
        { id = 'research', head = 'Research Lv', card = 'chips', cardLabel = 'Research level' },
        { id = 'name', head = 'Upgrade', card = 'head' }, { id = 'bonus', head = 'Bonus', card = 'body' },
        { id = 'perLevel', head = 'Bonus per Lv', card = 'chips', cardLabel = 'Bonus per level' },
        { id = 'max', head = 'Max Lv', card = 'chips', cardLabel = 'Max level' },
        { id = 'first', head = 'First Cost', card = 'chips' }, { id = 'mult', head = 'Cost Mult', card = 'chips' },
        { id = 'toMax', head = 'Cost to Max', card = 'foot' } } })
end

return p