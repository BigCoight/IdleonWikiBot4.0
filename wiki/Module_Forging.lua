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
    local out = {
        '{| class="wikitable"',
        '! Tab !! Slots !! Card !! Roll',
    }
    for _, one in ipairs(cards.tabs) do
        out[#out + 1] = '|-'
        out[#out + 1] = table.concat({
            '| ', one.tab, ' || ', one.firstSlot, '&ndash;', one.lastSlot,
            ' || {{ItemDisplay|', one.card, '}} || 1 to ', exact(one.roll),
        })
    end
    out[#out + 1] = '|}'

    out[#out + 1] = '{| class="wikitable"'
    out[#out + 1] = '! Puff Puff Go level !! Multiplier'
    for _, one in ipairs(cards.multipliers) do
        out[#out + 1] = '|-'
        out[#out + 1] = '| ' .. levels(one) .. ' || &times;' .. amount(one.multiplier)
    end
    out[#out + 1] = '|}'

    -- The examples: a column per roll size at the lowest and highest multiplier.
    local head = { '! rowspan="2" | Bars taken' }
    local under = {}
    for _, roll in ipairs(cards.rolls) do
        head[#head + 1] = '! colspan="' .. count(roll.certain) .. '" | ' .. tabs(roll.tabs)
        for _, one in ipairs(roll.certain) do
            under[#under + 1] = '! &times;' .. amount(one.multiplier)
        end
    end
    out[#out + 1] = '{| class="wikitable" style="text-align:center"'
    out[#out + 1] = table.concat(head, '\n')
    out[#out + 1] = '|-'
    out[#out + 1] = table.concat(under, '\n')
    for _, row in ipairs(cards.examples) do
        local cells = { '| ' .. amount(row.bars) }
        for _, one in ipairs(row.chances) do cells[#cells + 1] = chance(one.chance) end
        out[#out + 1] = '|-'
        out[#out + 1] = table.concat(cells, ' || ')
    end
    local certain = { "| '''Certain from'''" }
    for _, roll in ipairs(cards.rolls) do
        for _, one in ipairs(roll.certain) do certain[#certain + 1] = exact(one.bars) end
    end
    out[#out + 1] = '|-'
    out[#out + 1] = table.concat(certain, ' || ')
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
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