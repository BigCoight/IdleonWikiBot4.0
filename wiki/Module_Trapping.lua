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

-- A multiplier the tier gives, its rate an hour (the multiplier over the
-- tier's length) beneath in small type. A 0 the game gives is written as 0.
local function multiplier(value, minutes)
    return T.amount(value) .. '&times;<br><small>' .. T.amount(HOUR / minutes * value) .. '&times;/h</small>'
end

-- A box multiplies experience or shiny chance, never both (the game's kind
-- column): a shiny box is one with a shiny multiplier on any tier.
local function isShiny(box)
    for _, tier in ipairs(box.tiers) do
        if tier.shiny > 0 then return true end
    end
    return false
end

-- A box's tiers, inside its card: a table at every width, never cards in a card.
local function tiers(frame, box, shiny)
    local rows = {}
    for at, tier in ipairs(box.tiers) do
        rows[#rows + 1] = { key = at, cells = { time = time(tier.minutes),
            qty = multiplier(tier.qty, tier.minutes),
            other = multiplier(shiny and tier.shiny or tier.xp, tier.minutes) } }
    end
    return T.draw(frame, { name = 'tiers', form = 'table', title = false, class = 'wikitable',
        caption = 'Time and multipliers', rows = rows, columns = {
            { id = 'time', head = 'Time' }, { id = 'qty', head = 'Qty' },
            { id = 'other', head = shiny and 'Shiny' or 'EXP' } } })
end

-- One card a box: its picture, its name, what it multiplies, and its tiers.
-- `own` marks the box the page's trap adds.
local function draw(frame, last, caption, own)
    local rows = {}
    for _, box in ipairs(data.boxes) do
        if box.box <= last then
            local shiny = isShiny(box)
            rows[#rows + 1] = { key = box.name, cells = {
                image = '[[File:' .. box.name .. '.png|link=' .. box.name .. ']]',
                name = '[[' .. box.name .. ']]',
                kind = shiny and 'Qty and Shiny' or 'Qty and EXP',
                added = (box.box == own) and 'Added by this trap' or nil,
                tiers = tiers(frame, box, shiny) } }
        end
    end
    return T.draw(frame, { name = 'boxes', form = 'upgrade', caption = caption, rows = rows, columns = {
        { id = 'image', head = 'Image', role = 'image' }, { id = 'name', head = 'Box' },
        { id = 'kind', head = 'Multiplies', chip = 'small' }, { id = 'added', head = 'Trap', chip = 'small' },
        { id = 'tiers', head = 'Tiers', role = 'long' } } })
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
