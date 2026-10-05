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
local Numbers = require('Module:NumberFormater')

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

-- A value as the gadget's game format first writes it: the figure on the
-- game's ladder, with the full figure on hover only from 1,000 up (1.15 K over
-- 1,150). A rounded small value gets no hover, which the gadget would empty.
local function shown(value)
    if math.abs(value) >= 1000 then return T.amount(value) end
    return Numbers.formatnumber((string.format('%.10f', value):gsub('0+$', ''):gsub('%.$', '')))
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

-- The multipliers a box touches: each that is above 0 on any of its tiers. A
-- box multiplies experience or shiny chance, never both (the game's kind
-- column), and Natural Traps' quantity is 0 on every tier.
local KINDS = { { 'qty', 'Qty' }, { 'xp', 'EXP' }, { 'shiny', 'Shiny' } }

local function touched(box, kind)
    for _, tier in ipairs(box.tiers) do
        if tier[kind] > 0 then return true end
    end
    return false
end

-- What a box multiplies, for its chip: the multipliers it touches.
local function kinds(box)
    local names = {}
    for _, kind in ipairs(KINDS) do
        if touched(box, kind[1]) then names[#names + 1] = kind[2] end
    end
    return table.concat(names, ' and ')
end

-- One line of a card's foot, in Module:GameTable's foot markup.
local function footLine(label, value)
    return '<div class="gt-cost"><span class="gt-label">' .. label .. '</span><span class="gt-value">' ..
        value .. '</span></div>'
end

-- A box's card text: a slider over its tiers, and below it the time and the
-- multipliers the box touches at the tier it is on, each written as
-- {{Numdisplay}} writes it with its rate an hour (the multiplier over the
-- tier's length) beside it in brackets. A 0 the game gives on some tiers is
-- written as 0. The lines are written here rather than as GameTable foot
-- columns, which draw a dash on a card without the field: a box shows only the
-- lines it has. Each field's id names its box (trap3tier), so the fields are
-- the page's and a slider moves only its own card. Before the gadget runs the
-- first tier shows. A unit is text after its field, not the gadget's suffix.
local function text(box)
    local id = 'trap' .. box.box
    local tier = id .. 'tier'
    local count, times, values, rates = 0, {}, {}, {}
    for _, kind in ipairs(KINDS) do values[kind[1]], rates[kind[1]] = {}, {} end
    for at, one in ipairs(box.tiers) do
        count = at
        times[at] = time(one.minutes)
        for _, kind in ipairs(KINDS) do
            values[kind[1]][at], rates[kind[1]][at] = one[kind[1]], HOUR / one.minutes * one[kind[1]]
        end
    end
    local function pick(name, choices)
        return field(id .. name, { { 'type', 'plain' }, { 'formula', tier .. '-1' }, { 'format', 'pick' },
            { 'choices', mw.text.jsonEncode(choices) } }, choices[1])
    end
    local function multiplier(kind)
        local game = { { 'type', 'plain' }, { 'format', 'game' } }
        return field(id .. kind, { game[1], game[2], { 'formula', atTier(tier, values[kind]) } },
                shown(values[kind][1])) .. '&times; (' ..
            field(id .. kind .. 'Rate', { game[1], game[2], { 'formula', atTier(tier, rates[kind]) } },
                shown(rates[kind][1])) .. '&times;/h)'
    end
    local labels = {}
    for at = 1, count do labels[at] = 'Tier ' .. at .. ' of ' .. count end
    local lines = { footLine('Time', pick('time', times)) }
    for _, kind in ipairs(KINDS) do
        if touched(box, kind[1]) then lines[#lines + 1] = footLine(kind[2], multiplier(kind[1])) end
    end
    return field(tier, { { 'type', 'range' }, { 'min', '1' }, { 'max', tostring(count) }, { 'step', '1' } },
            '1', 'Tier') .. ' ' .. pick('tierName', labels) ..
        '<div class="gt-costs">' .. table.concat(lines) .. '</div>'
end

-- One card a box: its picture, its name, what it multiplies, its slider, and
-- the tier's time and multipliers. `own` marks the box the page's trap adds.
local function draw(frame, last, caption, own)
    local rows = {}
    for _, box in ipairs(data.boxes) do
        if box.box <= last then
            rows[#rows + 1] = { key = box.name, cells = {
                image = '[[File:' .. box.name .. '.png|link=' .. box.name .. ']]',
                name = '[[' .. box.name .. ']]',
                kind = kinds(box),
                added = (box.box == own) and 'Added by this trap' or nil,
                text = text(box) } }
        end
    end
    return T.draw(frame, { name = 'boxes', form = 'upgrade', caption = caption, rows = rows, columns = {
        { id = 'image', head = 'Image', role = 'image' }, { id = 'name', head = 'Box' },
        { id = 'kind', head = 'Multiplies', chip = 'small' }, { id = 'added', head = 'Trap', chip = 'small' },
        { id = 'text', head = 'Tiers', role = 'long' } } }) ..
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
