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

local function sortValue(value)
    return 'data-sort-value="' .. string.format('%.10g', value) .. '"'
end

local COLUMNS = {
    { id = 'box', head = 'Box' },
    { id = 'time', head = 'Time', align = 'center' },
    { id = 'qty', head = 'Qty', align = 'center' },
    { id = 'xp', head = 'EXP', align = 'center' },
    { id = 'shiny', head = 'Shiny', align = 'center' },
    { id = 'qtyRate', head = 'Qty/h', align = 'center' },
    { id = 'xpRate', head = 'EXP/h', align = 'center' },
    { id = 'shinyRate', head = 'Shiny/h', align = 'center' },
}

-- A multiplier and its rate an hour (the multiplier over the tier's length),
-- each with its sort value. A box multiplies experience or shiny chance, never
-- both (the game's kind column): the one it does not have is left empty, and a
-- 0 the game gives is written as 0.
local function multiplier(row, id, value, minutes)
    if value == nil then return end
    local rate = HOUR / minutes * value
    row.cells[id] = T.amount(value) .. '&times;'
    row.cells[id .. 'Rate'] = T.amount(rate) .. '&times;/h'
    row.attrs[id] = sortValue(value)
    row.attrs[id .. 'Rate'] = sortValue(rate)
end

-- One box's rows: its picture and name on each tier, so a sorted table keeps
-- every row's box.
local function rows(box, out)
    local name = '[[File:' .. box.name .. '.png|36px|link=' .. box.name .. ']] [[' .. box.name .. ']]'
    for at, tier in ipairs(box.tiers) do
        local shiny = tier.shiny > 0 and tier.shiny or nil
        local row = { key = box.box .. '-' .. at, cells = { box = name, time = time(tier.minutes) },
            attrs = { box = sortValue(box.box), time = sortValue(tier.minutes) } }
        multiplier(row, 'qty', tier.qty, tier.minutes)
        multiplier(row, 'xp', (not shiny) and tier.xp or nil, tier.minutes)
        multiplier(row, 'shiny', shiny, tier.minutes)
        out[#out + 1] = row
    end
end

local function draw(frame, last, caption)
    local out = {}
    for _, box in ipairs(data.boxes) do
        if box.box <= last then rows(box, out) end
    end
    return T.draw(frame, { name = 'boxes', form = 'table', class = 'wikitable sortable',
        caption = caption, rows = out, columns = COLUMNS })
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
    return draw(frame or mw.getCurrentFrame(), own, 'Trap Data') .. '\n' .. line
end

--- {{#invoke:Trapping|item|item=<internal name>}}: p.forItem, for a page.
function p.item(frame)
    return p.forItem(frame.args.item or frame.args[1] or '', frame) or ''
end

return p
