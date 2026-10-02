-- Draws the trap box types from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Trapping/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation.
--
-- p.boxes          every box type, each under the trap that first unlocks it:
--                  the Trapping page's table
-- p.forItem(item)  the box types a trap can choose, 1 to its own, for its item
--                  page (Module:ItemSections calls it); nil for no trap
-- p.item           the same, {{#invoke:Trapping|item|item=<internal name>}}

local data = mw.loadJsonData('Module:Trapping/data.json')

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

-- A multiplier and its rate an hour; a multiplier the box does not have is
-- left empty, as {{Traps/head}}'s columns expect.
local function multiplier(value, minutes)
    if not value then return '', '' end
    return round2(value) .. 'x', round2(HOUR / minutes * value) .. 'x/h'
end

-- One box's rows, in {{Traps/row}}'s layout: picture and name over all its
-- tiers, then each tier's time, multipliers and their rates an hour. A box
-- multiplies experience or shiny chance, never both (the game's kind column).
local function rows(box)
    local out, count = {}, 0
    for _ in ipairs(box.tiers) do count = count + 1 end
    for at, tier in ipairs(box.tiers) do
        local shiny = tier.shiny > 0 and tier.shiny or nil
        local xp = (not shiny) and tier.xp or nil
        local qty, qtyRate = multiplier(tier.qty, tier.minutes)
        local xpCell, xpRate = multiplier(xp, tier.minutes)
        local shinyCell, shinyRate = multiplier(shiny, tier.minutes)
        out[#out + 1] = '|-'
        if at == 1 then
            out[#out + 1] = '| rowspan="' .. count .. '" | [[File:' .. box.name .. '.png]]'
            out[#out + 1] = '| rowspan="' .. count .. '" | [[' .. box.name .. ']]'
        end
        out[#out + 1] = '|data-sort-value="' .. string.format('%.10g', tier.minutes) .. '"|' .. time(tier.minutes)
        for _, cell in ipairs({ qty, xpCell, shinyCell, qtyRate, xpRate, shinyRate }) do
            out[#out + 1] = '|' .. cell
        end
    end
    return out
end

local function draw(frame, last)
    local out = { '{{Traps/head}}' }
    for _, box in ipairs(data.boxes) do
        if box.box <= last then
            for _, line in ipairs(rows(box)) do out[#out + 1] = line end
        end
    end
    out[#out + 1] = '|}'
    return frame:preprocess(table.concat(out, '\n'))
end

function p.boxes(frame)
    local last = 0
    for _, box in ipairs(data.boxes) do last = math.max(last, box.box) end
    return draw(frame, last)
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
    return draw(frame or mw.getCurrentFrame(), own) .. '\n' .. line
end

--- {{#invoke:Trapping|item|item=<internal name>}}: p.forItem, for a page.
function p.item(frame)
    return p.forItem(frame.args.item or frame.args[1] or '', frame) or ''
end

return p
