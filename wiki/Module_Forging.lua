-- Draws the forge's card drop from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Forging/data.json and is written by the bot from
-- the game's own code. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.cards   the four tabs (slots, card, roll), the Puff Puff Go multiplier by
--           level, and the chance per collection for a few stack sizes
-- p.value   one number of the rule, for a sentence: moreThanBars, fewestBars,
--           exponent, perLevel, maxLevel, maxBonus

local T = require('Module:GameTable')
local data = mw.loadJsonData('Module:Forging/data.json')
local p = {}

local lang = mw.language.getContentLanguage()

-- An exact figure, written in full: a roll or a bar count is compared exactly,
-- and Numdisplay would round 215,443,470 to 215 M.
local function exact(n)
    return lang:formatNum(tonumber(n) or 0)
end

local function amount(n)
    return '{{Numdisplay|' .. string.format('%.10g', n) .. '}}'
end

-- A chance as the wiki draws one. 1 is written out: {{Chancedisplay|1}} says
-- "1 in 1", and a chance of 0 is never drawn.
local function chance(p)
    if p >= 1 then return 'Certain' end
    if p <= 0 then return '&mdash;' end
    return '{{Chancedisplay|' .. string.format('%.10f', p):gsub('0+$', '') .. '}}'
end

-- How many entries a list from mw.loadJsonData holds. Its tables are read-only
-- proxies whose `#` is 0.
local function count(list)
    local found = 0
    for _ in ipairs(list) do found = found + 1 end
    return found
end

local function tabs(list)
    local last = count(list)
    if last == 1 then return 'Tab ' .. list[1] end
    return 'Tabs ' .. list[1] .. '&ndash;' .. list[last]
end

local function levels(one)
    if one.fromLevel == one.toLevel then return tostring(one.fromLevel) end
    return one.fromLevel .. '&ndash;' .. one.toLevel
end

function p.cards(frame)
    local cards = data.cards
    if not cards then return '' end
    local out = {}

    local tabRows = {}
    for _, one in ipairs(cards.tabs) do
        tabRows[#tabRows + 1] = { key = one.tab, cells = {
            tab = one.tab, slots = one.firstSlot .. '&ndash;' .. one.lastSlot,
            card = '{{ItemDisplay|' .. one.card .. '}}', roll = '1 to ' .. exact(one.roll) } }
    end
    out[#out + 1] = T.draw(frame, { name = 'cardTabs', rows = tabRows, columns = {
        { id = 'tab', head = 'Tab' }, { id = 'slots', head = 'Slots' }, { id = 'card', head = 'Card' },
        { id = 'roll', head = 'Roll' } } })

    local multipliers = {}
    for _, one in ipairs(cards.multipliers) do
        multipliers[#multipliers + 1] = { key = levels(one), cells = {
            level = levels(one), multiplier = '&times;' .. amount(one.multiplier) } }
    end
    out[#out + 1] = T.draw(frame, { name = 'cardMultipliers', rows = multipliers, columns = {
        { id = 'level', head = 'Puff Puff Go level' }, { id = 'multiplier', head = 'Multiplier' } } })

    -- The examples: a column per roll size at the lowest and highest
    -- multiplier, under two heading rows; chances compared across, a table.
    local head, under, columns = { '! rowspan="2" | Bars taken' }, {}, { { id = 'bars', head = 'Bars taken' } }
    for r, roll in ipairs(cards.rolls) do
        head[#head + 1] = '! colspan="' .. count(roll.certain) .. '" | ' .. tabs(roll.tabs)
        for c, one in ipairs(roll.certain) do
            under[#under + 1] = '! &times;' .. amount(one.multiplier)
            columns[#columns + 1] = { id = 'r' .. r .. 'c' .. c, head = '&times;' .. amount(one.multiplier) }
        end
    end
    local rows = { { raw = table.concat(head, '\n') }, { raw = table.concat(under, '\n') } }
    for _, row in ipairs(cards.examples) do
        local cells, at = { bars = amount(row.bars) }, 1
        for _, one in ipairs(row.chances) do
            cells[columns[at + 1].id] = chance(one.chance)
            at = at + 1
        end
        rows[#rows + 1] = { key = row.bars, cells = cells }
    end
    local certain, at = { bars = "'''Certain from'''" }, 1
    for _, roll in ipairs(cards.rolls) do
        for _, one in ipairs(roll.certain) do
            certain[columns[at + 1].id] = exact(one.bars)
            at = at + 1
        end
    end
    rows[#rows + 1] = { key = 'certain', cells = certain }
    out[#out + 1] = T.draw(frame, { name = 'cardChances', form = 'table', style = 'text-align:center',
        head = false, columns = columns, rows = rows })
    return table.concat(out, '\n')
end

local VALUES = {
    moreThanBars = true, fewestBars = true, exponent = true,
    perLevel = true, maxLevel = true, maxBonus = true,
}

function p.value(frame)
    local name = frame.args[1] or ''
    local cards = data.cards
    if not VALUES[name] or not cards or cards[name] == nil then
        return '<span class="error">Module:Forging: no value ' .. mw.text.nowiki(name) .. '</span>'
    end
    return frame:preprocess(amount(cards[name]))
end

return p