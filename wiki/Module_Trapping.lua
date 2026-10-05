-- Draws the trap box types from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Trapping/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.boxes          every box type, each under the trap that first unlocks it:
--                  the Trapping page's table (caption=)
-- p.forItem(item)  the box types a trap can choose, 1 to its own, for its item
--                  page (Module:ItemSections calls it); nil for no trap
-- p.item           the same, {{#invoke:Trapping|item|item=<internal name>}}

local data = mw.loadJsonData('Module:Trapping/data.json')
local T = require('Module:GameTable')

local p = {}

-- A tier of five days or more is written in days, below that in hours, below
-- an hour in minutes; to two places, the game's own times not being round.
local DAYS_FROM, HOUR, DAY = 7200, 60, 1440

local function round2(value)
    return string.format('%.10g', math.floor(value * 100 + 0.5) / 100)
end

local function time(minutes)
    if minutes >= DAYS_FROM then return round2(minutes / DAY) .. ' Days' end
    if minutes >= HOUR then return round2(minutes / HOUR) .. ' Hours' end
    return round2(minutes) .. ' Minutes'
end

-- A GameCalculator field (MediaWiki:Gadget-GameCalculator.js): `attrs` its
-- data-calculator-* attributes, `shown` what it holds before the gadget runs,
-- `label` its name for a screen reader.
local function field(id, attrs, shown, label)
    local out = { '<span class="gtc-field" id="gtc-field-' .. id .. '"' }
    if label then out[#out + 1] = ' aria-label="' .. label .. '"' end
    for _, pair in ipairs(attrs) do
        out[#out + 1] = ' data-calculator-' .. pair[1] .. '="' .. mw.text.encode(pair[2]) .. '"'
    end
    return table.concat(out) .. '>' .. shown .. '</span>'
end

local function number(value)
    return string.format('%.10g', value)
end

-- The value at the slider `tier`'s tier: switch(tier, 1, a, 2, b, ..., last).
local function atTier(tier, values)
    local parts = { 'switch(' .. tier }
    for at, value in ipairs(values) do
        if at < #values then parts[#parts + 1] = at end
        parts[#parts + 1] = number(value)
    end
    return table.concat(parts, ',') .. ')'
end

-- A box multiplies experience or shiny chance, never both (the game's kind
-- column): a shiny box is one with a shiny multiplier on any tier.
local function isShiny(box)
    for _, tier in ipairs(box.tiers) do
        if tier.shiny > 0 then return true end
    end
    return false
end

-- A box's card cells: a slider over its tiers in the text, and the time and
-- multipliers of the tier it is on as foot fields, each multiplier written as
-- {{Numdisplay}} writes it with its rate an hour (the multiplier over the
-- tier's length) beneath. A 0 the game gives is written as 0; the multiplier
-- the box does not have is left out. Each field's id names its box
-- (trap3tier), so a slider moves only its own card; the fields are the page's
-- (outside every gtc-container). Before the gadget runs the first tier shows.
-- A unit is text after its field, not the gadget's suffix.
local function cells(box, shiny)
    local id = 'trap' .. box.box
    local tier = id .. 'tier'
    local count, times, values = 0, {}, { qty = {}, xp = {}, shiny = {} }
    local rates = { qty = {}, xp = {}, shiny = {} }
    for at, one in ipairs(box.tiers) do
        count = at
        times[at] = time(one.minutes)
        for _, kind in ipairs({ 'qty', 'xp', 'shiny' }) do
            values[kind][at], rates[kind][at] = one[kind], HOUR / one.minutes * one[kind]
        end
    end
    local function pick(name, choices)
        return field(id .. name, { { 'type', 'plain' }, { 'formula', tier .. '-1' }, { 'format', 'pick' },
            { 'choices', mw.text.jsonEncode(choices) } }, choices[1])
    end
    local function multiplier(kind)
        local game = { { 'type', 'plain' }, { 'format', 'game' } }
        return field(id .. kind, { game[1], game[2], { 'formula', atTier(tier, values[kind]) } },
                T.amount(values[kind][1])) .. '&times;<br><small>' ..
            field(id .. kind .. 'Rate', { game[1], game[2], { 'formula', atTier(tier, rates[kind]) } },
                T.amount(rates[kind][1])) .. '&times;/h</small>'
    end
    local labels = {}
    for at = 1, count do labels[at] = 'Tier ' .. at .. ' of ' .. count end
    return {
        slider = field(tier, { { 'type', 'range' }, { 'min', '1' }, { 'max', tostring(count) }, { 'step', '1' } },
            '1', 'Tier') .. ' ' .. pick('tierName', labels),
        time = pick('time', times),
        qty = multiplier('qty'),
        xp = (not shiny) and multiplier('xp') or nil,
        shiny = shiny and multiplier('shiny') or nil,
    }
end

-- One card a box: its picture, its name, what it multiplies, its slider, and
-- the tier's time and multipliers. `own` marks the box the page's trap adds.
local function draw(frame, last, caption, own)
    local rows = {}
    for _, box in ipairs(data.boxes) do
        if box.box <= last then
            local shiny = isShiny(box)
            local row = cells(box, shiny)
            row.image = '[[File:' .. box.name .. '.png|link=' .. box.name .. ']]'
            row.name = '[[' .. box.name .. ']]'
            row.kind = shiny and 'Qty and Shiny' or 'Qty and EXP'
            row.added = (box.box == own) and 'Added by this trap' or nil
            rows[#rows + 1] = { key = box.name, cells = row }
        end
    end
    return T.draw(frame, { name = 'boxes', form = 'upgrade', caption = caption, rows = rows, columns = {
        { id = 'image', head = 'Image', role = 'image' }, { id = 'name', head = 'Box' },
        { id = 'kind', head = 'Multiplies', chip = 'small' }, { id = 'added', head = 'Trap', chip = 'small' },
        { id = 'slider', head = 'Tier', role = 'long' },
        { id = 'time', head = 'Time', chip = 'big' }, { id = 'qty', head = 'Qty', chip = 'big' },
        { id = 'xp', head = 'EXP', chip = 'big' }, { id = 'shiny', head = 'Shiny', chip = 'big' } } }) ..
        -- The GameCalculator gadget loads only on pages in its category.
        '[[Category:Pages using gadget GameCalculator]]'
end

function p.boxes(frame)
    local last = 0
    for _, box in ipairs(data.boxes) do last = math.max(last, box.box) end
    return draw(frame, last, frame.args.caption or 'Trap Box Efficiency')
end

--- The table for a trap item's page, or nil for an item that is no trap.
function p.forItem(item, frame)
    local own = data.traps[item]
    if not own then return nil end
    local box = data.boxes[own]
    local line
    -- The box's owner is the trap it is named after, the first to unlock it.
    if box.owner == item then
        line = "This trap adds the '''" .. box.name .. "''' box to those before it."
    else
        line = "This trap chooses the same boxes as '''[[" .. box.name .. "]]'''."
    end
    return draw(frame or mw.getCurrentFrame(), own, 'Trap Data', box.owner == item and own or nil) .. '\n' .. line
end

--- {{#invoke:Trapping|item|item=<internal name>}}: p.forItem, for a page.
function p.item(frame)
    return p.forItem(frame.args.item or frame.args[1] or '', frame) or ''
end

return p
