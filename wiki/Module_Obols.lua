-- Draws the obol altar's slots and the obol tiers from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Obols/data.json and is written by the bot from the
-- game's own lists. Do not edit that page: the next run replaces it. This module
-- is safe to edit -- it is presentation.
--
-- p.slots       one tab's slots (tab=personal or family), a row of the table
--               per row of the altar: each slot's level and shape
-- p.combining   each tier that combines: the chance it succeeds and loses the
--               obols, and what combining two costs
-- p.reroll      each stat's chance on one reroll roll, per obol shape, and its range
-- p.fragmenting each tier: the fragments an obol breaks into, without and with
--               the achievement

local data = mw.loadJsonData('Module:Obols/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

local CAPTIONS = { personal = 'Personal Obol Level Reqs', family = 'Family Obol Level Reqs' }

function p.slots(frame)
    local tab = frame.args.tab or 'personal'
    local rows = data.slots[tab]
    if not rows then
        return '<span class="error">Module:Obols: tab=' .. mw.text.nowiki(tab) .. ' is not personal or family</span>'
    end
    -- One row a line of slots, as the altar lays them out.
    local most, out = 0, {}
    for at, row in ipairs(rows) do
        local cells = {}
        for n, slot in ipairs(row) do
            cells['slot' .. n] = "'''" .. string.format('%d', slot.level) .. "'''<br>" .. slot.shape
        end
        -- Counted as walked: # on a mw.loadJsonData table is 0.
        for n in ipairs(row) do most = math.max(most, n) end
        out[#out + 1] = { key = string.format('%d', at), cells = cells }
    end
    local columns = {}
    for n = 1, most do columns[#columns + 1] = { id = 'slot' .. n, head = 'Slot ' .. n, align = 'center' } end
    return T.draw(frame, { name = 'slots', form = 'table', head = false, title = false, caption = CAPTIONS[tab],
        class = 'wikitable', style = 'text-align:center; min-width:45%;', rows = out, columns = columns })
end

local function percent(value)
    return T.chance(value)
end

function p.combining(frame)
    local heads, success, loss, fragments, coins = { '' }, { 'Success' }, { 'Lost Obol' }, { 'Frag. Cost' }, { 'Gold Cost' }
    for _, tier in ipairs(data.tiers) do
        if tier.combines then
            heads[#heads + 1] = tier.name
            success[#success + 1] = percent(tier.success)
            loss[#loss + 1] = tier.loss > 0 and percent(tier.loss) or '0%'
            fragments[#fragments + 1] = T.amount(tier.fragmentCost)
            coins[#coins + 1] = '{{Coindisplay|' .. string.format('%d', tier.coinCost) .. '}}'
        end
    end
    local columns = { { id = 'what', head = '' } }
    for at = 2, #heads do columns[#columns + 1] = { id = 'tier' .. at, head = heads[at], align = 'center' } end
    local rows = {}
    for _, row in ipairs({ success, loss, fragments, coins }) do
        local cells = { what = row[1] }
        for at = 2, #row do cells['tier' .. at] = row[at] end
        rows[#rows + 1] = { key = row[1], cells = cells }
    end
    return T.draw(frame, { name = 'combining', form = 'table', class = 'wikitable', rows = rows, columns = columns })
end

--- A chance as the reroll table writes it: a percentage to three figures.
local function share(value)
    if value == 0 then return '0%' end
    return (string.format('%.3g', value * 100)) .. '%'
end

function p.reroll(frame)
    local reroll = data.reroll
    local columns = { { id = 'stat', head = 'Type' } }
    for _, shape in ipairs(reroll.shapes) do columns[#columns + 1] = { id = shape, head = shape, align = 'center' } end
    local rows = {}
    for _, row in ipairs(reroll.rows) do
        local cells = { stat = row.stat }
        -- A roll's top is a number, or a curve of the obol's tier.
        local high = row.highCurve and PerLevel.text(row.highCurve) or row.high
        local range = row.low and (string.format('%d', row.low) .. ' ~ +' .. high) or nil
        for _, shape in ipairs(reroll.shapes) do
            local chance = row.chances[shape] or 0
            cells[shape] = (chance > 0 and range) and (share(chance) .. ': ' .. range) or share(chance)
        end
        rows[#rows + 1] = { key = row.stat, cells = cells }
    end
    -- A roll whose top grows with the obol's tier names each tier's number.
    local key = {}
    for _, tier in ipairs(data.tiers) do key[#key + 1] = tier.name .. ' ' .. string.format('%d', tier.tier) end
    return T.draw(frame, { name = 'reroll', form = 'table', class = 'wikitable', style = 'text-align: center; width:100%;',
        caption = frame.args.caption, rows = rows, columns = columns }) ..
        "\n''Tier: " .. table.concat(key, ', ') .. ".''"
end

function p.fragmenting(frame)
    local rows = {}
    for _, tier in ipairs(data.tiers) do
        rows[#rows + 1] = { key = tier.name, cells = {
            tier = tier.name, base = T.amount(tier.fragments), achievement = T.amount(tier.fragmentsWithAchievement),
        } }
    end
    return T.draw(frame, { caption = frame.args.caption or 'Obol Fragmenting', rows = rows, columns = { { id = 'tier', head = 'Tier' },
        { id = 'base', head = 'Base Fragments' }, { id = 'achievement', head = 'Fragments w/ Achievement' } } })
end

return p
